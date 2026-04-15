"""
VisionSpeak Scene State
Stores the previous scene state and computes meaningful diffs so that
the system speaks ONLY when something noteworthy has changed.

This is the "system design" layer:
  - What objects are present vs. absent?
  - What interaction changed?
  - What motion started or stopped?
  - How much has an object moved?

SceneStateManager.should_announce(observations, tracked) → (bool, str)
  Returns (True, reason_for_speaking) or (False, "").
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

from app.vision.tracker import TrackedObject
from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


# ── Snapshot of a single object's state ──────────────────────────────────────

@dataclass
class ObjectSnapshot:
    """Lightweight record of an object's state at a point in time."""
    track_id:   int
    class_name: str
    zone:       str
    motion:     str
    centre:     Tuple[float, float]

    def movement_delta(self, other: "ObjectSnapshot") -> float:
        """Pixel distance between this and another snapshot."""
        return (
            (self.centre[0] - other.centre[0]) ** 2
            + (self.centre[1] - other.centre[1]) ** 2
        ) ** 0.5


# ── Scene State Manager ───────────────────────────────────────────────────────

class SceneStateManager:
    """
    Maintains a rolling memory of the last-announced scene and
    decides whether the current scene is different enough to warrant
    speaking again.

    Decision rules (any one triggers an announcement):
    ─────────────────────────────────────────────────
    R1  A new tracked object appeared that wasn't in last scene.
    R2  A tracked object disappeared (left scene).
    R3  The set of active interactions changed
        (e.g., person stopped working on laptop).
    R4  An object's motion descriptor changed meaningfully
        (e.g., person-1 went from stationary → moving left).
    R5  An object crossed into a new spatial zone.
    R6  Forced interval: even if nothing changed, speak every
        FORCED_ANNOUNCEMENT_INTERVAL seconds so the user knows
        the system is alive.
    R7  The very first announcement (cold start).
    """

    def __init__(self) -> None:
        self._last_snapshots:     Dict[int, ObjectSnapshot] = {}
        self._last_observations:  FrozenSet[str] = frozenset()
        self._last_class_set:     FrozenSet[str] = frozenset()
        self._last_announce_time: float = 0.0
        self._first_announce_done: bool = False

        # Minimum silence between ANY two announcements (hard floor)
        self._min_interval:    float = config.ANNOUNCEMENT_MIN_INTERVAL
        # If nothing changed, speak anyway after this many seconds
        self._forced_interval: float = config.ANNOUNCEMENT_FORCED_INTERVAL

    # ── Public API ─────────────────────────────────────────────────────────────

    def should_announce(
        self,
        observations: List[str],
        tracked:      List[TrackedObject],
    ) -> Tuple[bool, str]:
        """
        Decide whether to speak right now.

        Returns
        -------
        (True,  reason_string)  — go ahead and announce
        (False, "")             — stay silent
        """
        now = time.time()
        elapsed = now - self._last_announce_time

        # Hard floor: never speak more often than min_interval
        if elapsed < self._min_interval:
            return False, ""

        # R7: cold start
        if not self._first_announce_done and tracked:
            return True, "cold_start"

        curr_snapshots = {
            t.track_id: ObjectSnapshot(
                track_id=t.track_id,
                class_name=t.class_name,
                zone=t.zone,
                motion=t.motion,
                centre=t.centre,
            )
            for t in tracked
        }
        curr_obs   = frozenset(observations)
        curr_ids   = set(curr_snapshots)
        prev_ids   = set(self._last_snapshots)
        curr_classes = frozenset(t.class_name for t in tracked)

        # R1: new object appeared
        new_ids = curr_ids - prev_ids
        if new_ids:
            new_names = [curr_snapshots[i].class_name for i in new_ids]
            return True, f"new objects: {', '.join(new_names)}"

        # R2: object disappeared
        gone_ids = prev_ids - curr_ids
        if gone_ids:
            gone_names = [self._last_snapshots[i].class_name for i in gone_ids]
            return True, f"objects left: {', '.join(gone_names)}"

        # R3: interactions changed
        if curr_obs != self._last_observations:
            added   = curr_obs - self._last_observations
            removed = self._last_observations - curr_obs
            parts = []
            if added:   parts.append(f"new: {list(added)[:2]}")
            if removed: parts.append(f"ended: {list(removed)[:2]}")
            return True, f"scene changed — {'; '.join(parts)}"

        # R4: motion descriptor changed for any confirmed track
        for tid, snap in curr_snapshots.items():
            prev = self._last_snapshots.get(tid)
            if prev and snap.motion != prev.motion and snap.motion != "stationary":
                return True, f"{snap.class_name}-{tid} motion changed to {snap.motion}"

        # R5: zone crossing for any confirmed track
        for tid, snap in curr_snapshots.items():
            prev = self._last_snapshots.get(tid)
            if prev and snap.zone != prev.zone:
                return True, f"{snap.class_name}-{tid} moved to {snap.zone}"

        # R6: forced keep-alive interval
        if elapsed >= self._forced_interval and observations:
            return True, "keep_alive"

        return False, ""

    def commit(
        self,
        observations: List[str],
        tracked:      List[TrackedObject],
    ) -> None:
        """
        Call after a successful announcement to update state memory.
        """
        self._last_snapshots = {
            t.track_id: ObjectSnapshot(
                track_id=t.track_id,
                class_name=t.class_name,
                zone=t.zone,
                motion=t.motion,
                centre=t.centre,
            )
            for t in tracked
        }
        self._last_observations  = frozenset(observations)
        self._last_class_set     = frozenset(t.class_name for t in tracked)
        self._last_announce_time = time.time()
        self._first_announce_done = True
        logger.debug("State committed. %d tracks, %d observations.",
                     len(self._last_snapshots), len(observations))

    def reset(self) -> None:
        """Clear all state (e.g., on scene change or restart)."""
        self._last_snapshots.clear()
        self._last_observations  = frozenset()
        self._last_class_set     = frozenset()
        self._last_announce_time = 0.0
        self._first_announce_done = False
        logger.info("Scene state reset.")

    # ── Diagnostics ────────────────────────────────────────────────────────────

    @property
    def seconds_since_last_announce(self) -> float:
        return time.time() - self._last_announce_time

    @property
    def tracked_ids(self) -> Set[int]:
        return set(self._last_snapshots)
