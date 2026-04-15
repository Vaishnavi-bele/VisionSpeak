"""
VisionSpeak Tracker
SORT (Simple Online and Realtime Tracking) implementation.

Pure NumPy — no extra dependencies beyond what's already required.
Assigns persistent integer IDs to detected objects across frames using
Kalman filtering + Hungarian algorithm (scipy.optimize.linear_sum_assignment).

Reference: Bewley et al., 2016 — "Simple Online and Realtime Tracking"
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


# ── Kalman Filter for a single track ──────────────────────────────────────────

class KalmanBoxTracker:
    """
    Tracks a bounding box with a constant-velocity Kalman filter.

    State vector: [cx, cy, s, r, dcx, dcy, ds]
      cx, cy  — centre x/y
      s       — area (scale)
      r       — aspect ratio (width/height, kept constant)
      dcx,dcy — velocity of centre
      ds      — velocity of area

    Observation: [cx, cy, s, r]
    """

    _count = 0  # global ID counter

    def __init__(self, bbox: Tuple[int, int, int, int]):
        KalmanBoxTracker._count += 1
        self.id = KalmanBoxTracker._count
        self.hits = 1
        self.hit_streak = 1
        self.age = 0
        self.time_since_update = 0
        self._history: List[np.ndarray] = []

        # State transition matrix (7×7)
        self.F = np.eye(7)
        for i in range(4):
            self.F[i, i + 3] = 1.0

        # Measurement matrix (4×7)
        self.H = np.zeros((4, 7))
        np.fill_diagonal(self.H, 1.0)

        # Measurement noise
        self.R = np.eye(4)
        self.R[2:, 2:] *= 10.0

        # Process noise
        self.Q = np.eye(7)
        self.Q[4:, 4:] *= 0.01

        # Covariance
        self.P = np.eye(7)
        self.P[4:, 4:] *= 1000.0
        self.P *= 10.0

        # Initial state
        self.x = np.zeros((7, 1))
        self.x[:4] = _bbox_to_z(bbox)

    def predict(self) -> np.ndarray:
        """Advance the state estimate. Returns predicted bbox [x1,y1,x2,y2]."""
        if self.x[6] + self.x[2] <= 0:
            self.x[6] = 0.0
        # x = F x
        self.x = self.F @ self.x
        # P = F P F' + Q
        self.P = self.F @ self.P @ self.F.T + self.Q
        self.age += 1
        if self.time_since_update > 0:
            self.hit_streak = 0
        self.time_since_update += 1
        self._history.append(_z_to_bbox(self.x))
        return self._history[-1]

    def update(self, bbox: Tuple[int, int, int, int]) -> None:
        """Correct the state with a new detection."""
        self.time_since_update = 0
        self._history.clear()
        self.hits += 1
        self.hit_streak += 1

        z = _bbox_to_z(bbox)
        y = z - self.H @ self.x                        # innovation
        S = self.H @ self.P @ self.H.T + self.R        # innovation covariance
        K = self.P @ self.H.T @ np.linalg.inv(S)       # Kalman gain
        self.x = self.x + K @ y
        self.P = (np.eye(7) - K @ self.H) @ self.P

    def get_state(self) -> np.ndarray:
        """Return current bbox estimate [x1,y1,x2,y2]."""
        return _z_to_bbox(self.x)


def _bbox_to_z(bbox: Tuple[int, int, int, int]) -> np.ndarray:
    """Convert [x1,y1,x2,y2] to [cx, cy, s, r]."""
    x1, y1, x2, y2 = bbox
    w = x2 - x1
    h = y2 - y1
    cx = x1 + w / 2.0
    cy = y1 + h / 2.0
    s = float(w * h)
    r = w / float(h) if h > 0 else 1.0
    return np.array([[cx], [cy], [s], [r]], dtype=float)


def _z_to_bbox(z: np.ndarray) -> np.ndarray:
    """Convert [cx, cy, s, r] state to [x1,y1,x2,y2]."""
    s = max(z[2, 0], 1.0)
    r = z[3, 0]
    if s <= 0 or r <= 0 or np.isnan(s) or np.isnan(r):
        return np.array([0, 0, 0, 0])

    w = np.sqrt(abs(s * r))
    h = s / w if w > 0 else 1.0
    cx, cy = z[0, 0], z[1, 0]
    return np.array([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2])


def _iou_matrix(
    boxes_a: np.ndarray,   # (N, 4)
    boxes_b: np.ndarray,   # (M, 4)
) -> np.ndarray:           # (N, M)
    """Vectorised IoU between every pair of boxes."""
    if boxes_a.shape[0] == 0 or boxes_b.shape[0] == 0:
        return np.zeros((boxes_a.shape[0], boxes_b.shape[0]))

    ax1, ay1, ax2, ay2 = boxes_a[:, 0], boxes_a[:, 1], boxes_a[:, 2], boxes_a[:, 3]
    bx1, by1, bx2, by2 = boxes_b[:, 0], boxes_b[:, 1], boxes_b[:, 2], boxes_b[:, 3]

    inter_x1 = np.maximum(ax1[:, None], bx1[None, :])
    inter_y1 = np.maximum(ay1[:, None], by1[None, :])
    inter_x2 = np.minimum(ax2[:, None], bx2[None, :])
    inter_y2 = np.minimum(ay2[:, None], by2[None, :])

    inter_w = np.maximum(0.0, inter_x2 - inter_x1)
    inter_h = np.maximum(0.0, inter_y2 - inter_y1)
    inter   = inter_w * inter_h

    area_a  = (ax2 - ax1) * (ay2 - ay1)
    area_b  = (bx2 - bx1) * (by2 - by1)
    union   = area_a[:, None] + area_b[None, :] - inter

    return np.where(union > 0, inter / union, 0.0)


def _associate(
    detections: np.ndarray,    # (N, 4)  detection bboxes
    trackers:   np.ndarray,    # (M, 4)  predicted track bboxes
    iou_threshold: float = 0.3,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Match detections to tracks using the Hungarian algorithm.
    Returns (matched, unmatched_dets, unmatched_trks) index arrays.
    """
    from scipy.optimize import linear_sum_assignment  # lazy import

    if trackers.shape[0] == 0:
        return (
            np.empty((0, 2), dtype=int),
            np.arange(len(detections)),
            np.empty(0, dtype=int),
        )

    iou = _iou_matrix(detections, trackers)
    row_idx, col_idx = linear_sum_assignment(-iou)  # maximise IoU

    matched_mask = iou[row_idx, col_idx] >= iou_threshold
    matched       = np.stack([row_idx[matched_mask], col_idx[matched_mask]], axis=1)

    unmatched_dets = np.array(
        [d for d in range(len(detections)) if d not in matched[:, 0]],
        dtype=int,
    )
    unmatched_trks = np.array(
        [t for t in range(len(trackers)) if t not in matched[:, 1]],
        dtype=int,
    )
    return matched, unmatched_dets, unmatched_trks


# ── TrackedObject ─────────────────────────────────────────────────────────────

@dataclass
class TrackedObject:
    """
    A detection enriched with tracking identity and motion history.

    Fields
    ------
    track_id    : persistent integer ID across frames
    class_name  : YOLO class label
    confidence  : detection confidence
    bbox        : (x1, y1, x2, y2)  — current Kalman-smoothed bbox
    centre      : (cx, cy)           — current centre
    prev_centre : (cx, cy) or None   — centre from the previous frame
    zone        : spatial zone name  ("left", "centre", "right", etc.)
    motion      : motion descriptor  ("stationary", "moving left", …)
    age         : frames this track has existed
    """
    track_id:    int
    class_name:  str
    confidence:  float
    bbox:        Tuple[int, int, int, int]
    centre:      Tuple[float, float]
    prev_centre: Optional[Tuple[float, float]] = None
    zone:        str = "centre"
    motion:      str = "stationary"
    age:         int = 1

    @property
    def label(self) -> str:
        return f"{self.class_name}-{self.track_id}"


# ── SORT Tracker ──────────────────────────────────────────────────────────────

class SORTTracker:
    """
    Maintains a pool of KalmanBoxTrackers and returns TrackedObjects.

    Parameters
    ----------
    max_age        : frames to keep a track alive without any detection match
    min_hits       : frames a track must exist before being reported
    iou_threshold  : minimum IoU to associate a detection with a track
    frame_w/h      : frame dimensions for zone calculation
    """

    def __init__(
        self,
        max_age:       int   = config.TRACKER_MAX_AGE,
        min_hits:      int   = config.TRACKER_MIN_HITS,
        iou_threshold: float = config.TRACKER_IOU_THRESHOLD,
        frame_w:       int   = config.CAMERA_WIDTH,
        frame_h:       int   = config.CAMERA_HEIGHT,
    ):
        self._max_age       = max_age
        self._min_hits      = min_hits
        self._iou_threshold = iou_threshold
        self._frame_w       = frame_w
        self._frame_h       = frame_h
        self._trackers:  List[KalmanBoxTracker] = []
        self._class_map: Dict[int, str]  = {}    # track_id → class_name
        self._conf_map:  Dict[int, float] = {}   # track_id → confidence
        self._centres:   Dict[int, Tuple[float, float]] = {}  # previous centres
        self._frame_count = 0

        # Reset global ID counter so IDs start at 1 each run
        KalmanBoxTracker._count = 0

    # ── Public ─────────────────────────────────────────────────────────────────

    def update(
        self,
        detections: List,   # List[Detection] from detector.py
    ) -> List[TrackedObject]:
        """
        Feed current-frame detections into the tracker.
        Returns a list of TrackedObject for tracks that are confirmed
        (hit_streak >= min_hits OR frame_count <= min_hits).
        """
        self._frame_count += 1

        # 1. Predict all existing tracks
        predicted_bboxes = np.zeros((len(self._trackers), 4))
        dead_indices = []
        for i, trk in enumerate(self._trackers):
            p = trk.predict()
            if np.any(np.isnan(p)):
                dead_indices.append(i)
            else:
                predicted_bboxes[i] = p

        # Remove dead tracks
        for i in reversed(dead_indices):
            self._trackers.pop(i)
        predicted_bboxes = np.delete(predicted_bboxes, dead_indices, axis=0)

        # 2. Associate detections with predicted tracks
        det_bboxes = (
            np.array([d.bbox for d in detections], dtype=float)
            if detections else np.empty((0, 4))
        )
        matched, unmatched_dets, unmatched_trks = _associate(
            det_bboxes, predicted_bboxes, self._iou_threshold
        )

        # 3. Update matched tracks
        for det_i, trk_i in matched:
            det = detections[det_i]
            self._trackers[trk_i].update(det.bbox)
            tid = self._trackers[trk_i].id
            self._class_map[tid] = det.class_name
            self._conf_map[tid]  = det.confidence

        # 4. Create new tracks for unmatched detections
        for det_i in unmatched_dets:
            det = detections[det_i]
            t = KalmanBoxTracker(det.bbox)
            self._trackers.append(t)
            self._class_map[t.id] = det.class_name
            self._conf_map[t.id]  = det.confidence

        # 5. Remove stale tracks
        self._trackers = [
            t for t in self._trackers
            if t.time_since_update <= self._max_age
        ]

        # 6. Build output
        results: List[TrackedObject] = []
        for trk in self._trackers:
            if (
                trk.time_since_update > 1
                or (trk.hit_streak < self._min_hits and self._frame_count > self._min_hits)
            ):
                continue

            state = trk.get_state()

            if np.any(np.isnan(state)):
                continue  # skip bad track

            bbox = tuple(int(v) for v in state)
            tid  = trk.id
            cx   = (bbox[0] + bbox[2]) / 2.0
            cy   = (bbox[1] + bbox[3]) / 2.0

            prev = self._centres.get(tid)
            motion = self._compute_motion(prev, (cx, cy))
            zone   = self._compute_zone(cx, cy)
            self._centres[tid] = (cx, cy)

            results.append(TrackedObject(
                track_id    = tid,
                class_name  = self._class_map.get(tid, "unknown"),
                confidence  = self._conf_map.get(tid, 0.0),
                bbox        = bbox,
                centre      = (cx, cy),
                prev_centre = prev,
                zone        = zone,
                motion      = motion,
                age         = trk.hits,
            ))

        return results

    def reset(self) -> None:
        """Clear all tracks."""
        self._trackers.clear()
        self._class_map.clear()
        self._conf_map.clear()
        self._centres.clear()
        self._frame_count = 0
        KalmanBoxTracker._count = 0

    # ── Private ────────────────────────────────────────────────────────────────

    def _compute_motion(
        self,
        prev: Optional[Tuple[float, float]],
        curr: Tuple[float, float],
    ) -> str:
        """Return a human-readable motion descriptor."""
        if prev is None:
            return "appeared"

        dx = curr[0] - prev[0]
        dy = curr[1] - prev[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5

        threshold = config.MOTION_THRESHOLD_PX
        if dist < threshold:
            return "stationary"

        # Dominant axis
        if abs(dx) >= abs(dy):
            return "moving left" if dx < 0 else "moving right"
        else:
            return "moving up" if dy < 0 else "moving down"

    def _compute_zone(self, cx: float, cy: float) -> str:
        """Divide the frame into a 3×3 grid and return the zone name."""
        col = int(cx / self._frame_w * 3)
        row = int(cy / self._frame_h * 3)
        col = max(0, min(2, col))
        row = max(0, min(2, row))

        zones = [
            ["top-left",    "top-centre",    "top-right"],
            ["left",        "centre",        "right"],
            ["bottom-left", "bottom-centre", "bottom-right"],
        ]
        return zones[row][col]
