"""
VisionSpeak Detector
Wraps YOLOv8 inference and returns structured Detection objects.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import List, Optional

import cv2
import numpy as np

from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


@dataclass
class Detection:
    """A single detected object."""
    class_id:   int
    class_name: str
    confidence: float
    bbox:       tuple       # (x1, y1, x2, y2) in pixel coordinates
    track_id:   Optional[int] = field(default=None, compare=False)
    frame_count: int = field(default=1, compare=False)

    @property
    def area(self) -> int:
        x1, y1, x2, y2 = self.bbox
        return max(0, (x2 - x1)) * max(0, (y2 - y1))


class Detector:
    """
    Loads a YOLOv8 model and runs inference on frames.

    Lazy-loads the model on the first call to detect() so the import
    does not block application startup if ultralytics is slow to import.
    """

    def __init__(self, model_path: Optional[str] = None):
        self._model_path = model_path or config.MODEL_PATH
        self._model = None
        self._announce_set = (
            set(config.ANNOUNCE_CLASSES) if config.ANNOUNCE_CLASSES else None
        )

    # ── Public API ─────────────────────────────────────────────────────────────

    def detect(self, frame: np.ndarray) -> List[Detection]:
        """
        Run YOLOv8 inference on a BGR frame.

        Returns a list of Detection objects sorted by confidence (descending).
        """
        model = self._get_model()
        if model is None:
            return []

        results = model.predict(
            source=frame,
            conf=config.MODEL_CONFIDENCE,
            iou=config.MODEL_IOU_THRESHOLD,
            device=config.MODEL_DEVICE,
            max_det=config.MAX_DETECTIONS,
            verbose=False,
        )

        detections: List[Detection] = []
        for result in results:
            if result.boxes is None:
                continue
            for box in result.boxes:
                cls_id   = int(box.cls[0])
                cls_name = model.names.get(cls_id, f"class_{cls_id}")
                conf     = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Filter by allowed class list (if configured)
                if self._announce_set and cls_name not in self._announce_set:
                    continue

                detections.append(Detection(
                    class_id=cls_id,
                    class_name=cls_name,
                    confidence=conf,
                    bbox=(x1, y1, x2, y2),
                ))

        detections.sort(key=lambda d: d.confidence, reverse=True)
        return detections

    def annotate(self, frame: np.ndarray, detections: List[Detection]) -> np.ndarray:
        """Draw bounding boxes and labels onto a copy of the frame."""
        annotated = frame.copy()

        for det in detections:
            x1, y1, x2, y2 = det.bbox
            colour = self._class_colour(det.class_id)

            if config.DRAW_BOUNDING_BOXES:
                cv2.rectangle(annotated, (x1, y1), (x2, y2), colour, 2)

            if config.DRAW_LABELS:
                id_part = f"-{det.track_id}" if det.track_id is not None else ""
                label = f"{det.class_name}{id_part} {det.confidence:.0%}"
                (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
                cv2.rectangle(annotated, (x1, y1 - th - 6), (x1 + tw + 4, y1), colour, -1)
                cv2.putText(
                    annotated, label,
                    (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (255, 255, 255), 1, cv2.LINE_AA,
                )

        return annotated

    def annotate_tracked(self, frame: np.ndarray, tracked_objects) -> np.ndarray:
        """
        Draw bounding boxes with track IDs, zone, and motion onto a frame.
        Accepts a list of TrackedObject from the SORT tracker.
        """
        annotated = frame.copy()

        for t in tracked_objects:
            x1, y1, x2, y2 = t.bbox
            colour = self._class_colour(t.class_id if hasattr(t, 'class_id') else hash(t.class_name) % 80)

            if config.DRAW_BOUNDING_BOXES:
                cv2.rectangle(annotated, (x1, y1), (x2, y2), colour, 2)

            if config.DRAW_LABELS:
                label = f"{t.class_name}-{t.track_id} [{t.motion}]"
                (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.50, 1)
                cv2.rectangle(annotated, (x1, y1 - th - 6), (x1 + tw + 4, y1), colour, -1)
                cv2.putText(
                    annotated, label,
                    (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.50, (255, 255, 255), 1, cv2.LINE_AA,
                )
                # Draw zone in smaller text below the bbox
                zone_label = t.zone
                cv2.putText(
                    annotated, zone_label,
                    (x1 + 2, y2 + 14),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.40, colour, 1, cv2.LINE_AA,
                )

        return annotated

    # ── Private helpers ────────────────────────────────────────────────────────

    def _get_model(self):
        """Lazy-load the YOLO model."""
        if self._model is not None:
            return self._model

        if not os.path.exists(self._model_path):
            logger.error("Model not found at %s", self._model_path)
            return None

        try:
            from ultralytics import YOLO
            logger.info("Loading model from %s …", self._model_path)
            self._model = YOLO(self._model_path)
            logger.info("Model loaded successfully.")
        except Exception as exc:
            logger.exception("Failed to load YOLO model: %s", exc)
            return None

        return self._model

    @staticmethod
    def _class_colour(class_id: int) -> tuple:
        """Generate a consistent BGR colour for a class id."""
        np.random.seed(class_id + 42)
        colour = tuple(int(c) for c in np.random.randint(100, 255, 3))
        return colour
