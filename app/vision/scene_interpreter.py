"""
VisionSpeak Scene Interpreter
Rule-based spatial reasoning that turns tracked objects into
context-aware natural language — not just counting.

Architecture
------------
SceneInterpreter.interpret(tracked_objects) → List[str]

Each "rule" is a function that inspects the full list of TrackedObjects
and emits zero or more scene observations.  Rules run in priority order;
the first non-empty batch wins for the "headline" sentence, but
secondary observations are accumulated and de-duplicated.

Rule categories (in priority order):
  1. Interaction rules  – two objects doing something together
  2. Activity rules     – single object + spatial/motion context
  3. Presence rules     – fallback: just describe who/what is there
"""

from __future__ import annotations

import math
from typing import Callable, List, Optional, Tuple

from app.vision.tracker import TrackedObject
from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)

# ── Type alias ────────────────────────────────────────────────────────────────
Rule = Callable[[List[TrackedObject]], List[str]]


# ── Spatial helpers ───────────────────────────────────────────────────────────

def _centre_dist(a: TrackedObject, b: TrackedObject) -> float:
    """Euclidean distance between centres of two tracked objects."""
    return math.hypot(a.centre[0] - b.centre[0], a.centre[1] - b.centre[1])


def _bbox_overlap_ratio(a: TrackedObject, b: TrackedObject) -> float:
    """
    How much does bbox-b overlap bbox-a?
    Returns fraction of b's area that lies inside a (0.0–1.0).
    """
    ax1, ay1, ax2, ay2 = a.bbox
    bx1, by1, bx2, by2 = b.bbox
    ix1, iy1 = max(ax1, bx1), max(ay1, by1)
    ix2, iy2 = min(ax2, bx2), min(ay2, by2)
    iw, ih = max(0, ix2 - ix1), max(0, iy2 - iy1)
    inter = iw * ih
    area_b = max(1, (bx2 - bx1) * (by2 - by1))
    return inter / area_b


def _is_near(a: TrackedObject, b: TrackedObject, threshold_px: float = None) -> bool:
    """True when two objects are within threshold_px of each other."""
    thr = threshold_px or config.PROXIMITY_THRESHOLD_PX
    return _centre_dist(a, b) < thr


def _is_above(upper: TrackedObject, lower: TrackedObject) -> bool:
    """True when upper's bottom edge is above lower's top edge (upper is higher)."""
    return upper.bbox[3] < lower.bbox[1]


def _is_below(a: TrackedObject, b: TrackedObject) -> bool:
    return a.bbox[1] > b.bbox[3]


def _objects_of(tracked: List[TrackedObject], *names: str) -> List[TrackedObject]:
    return [t for t in tracked if t.class_name in names]


def _label(t: TrackedObject) -> str:
    """Human-readable label, e.g. 'person-1', 'cup-3'."""
    return t.label


# ── Individual rules ──────────────────────────────────────────────────────────

def _rule_person_on_laptop(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is working on a laptop'"""
    persons = _objects_of(tracked, "person")
    laptops = _objects_of(tracked, "laptop")
    observations = []
    for p in persons:
        for lap in laptops:
            if _is_near(p, lap) or _bbox_overlap_ratio(p, lap) > 0.1:
                observations.append(f"{_label(p)} is working on a laptop")
    return observations


def _rule_person_on_phone(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is on the phone'"""
    persons = _objects_of(tracked, "person")
    phones  = _objects_of(tracked, "cell phone")
    observations = []
    for p in persons:
        for ph in phones:
            if _is_near(p, ph, threshold_px=config.CAMERA_WIDTH * 0.20):
                observations.append(f"{_label(p)} is on the phone")
    return observations


def _rule_person_eating_drinking(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is eating' or 'person-1 is drinking'"""
    persons = _objects_of(tracked, "person")
    food    = _objects_of(tracked, "banana", "apple", "sandwich", "pizza",
                          "hot dog", "donut", "cake", "orange", "broccoli",
                          "carrot")
    drinks  = _objects_of(tracked, "cup", "wine glass", "bottle")
    observations = []
    for p in persons:
        for f in food:
            if _is_near(p, f):
                observations.append(f"{_label(p)} appears to be eating")
        for d in drinks:
            if _is_near(p, d, threshold_px=config.CAMERA_WIDTH * 0.25):
                observations.append(f"{_label(p)} is near a {d.class_name}")
    return observations


def _rule_person_watching_screen(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is watching a TV / monitor'"""
    persons = _objects_of(tracked, "person")
    screens = _objects_of(tracked, "tv", "monitor", "laptop")
    observations = []
    for p in persons:
        for s in screens:
            if _is_near(p, s, threshold_px=config.CAMERA_WIDTH * 0.5):
                observations.append(f"{_label(p)} is watching a {s.class_name}")
    return observations


def _rule_person_reading(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is reading a book'"""
    persons = _objects_of(tracked, "person")
    books   = _objects_of(tracked, "book")
    observations = []
    for p in persons:
        for b in books:
            if _is_near(p, b):
                observations.append(f"{_label(p)} is reading a book")
    return observations


def _rule_person_with_pet(tracked: List[TrackedObject]) -> List[str]:
    """'person-1 is with a dog'"""
    persons = _objects_of(tracked, "person")
    pets    = _objects_of(tracked, "dog", "cat", "bird")
    observations = []
    for p in persons:
        for pet in pets:
            if _is_near(p, pet, threshold_px=config.CAMERA_WIDTH * 0.4):
                observations.append(f"{_label(p)} is with a {pet.class_name}")
    return observations


def _rule_object_on_surface(tracked: List[TrackedObject]) -> List[str]:
    """
    'a cup is on the table'
    Fires when a small object is spatially above (y-wise, in image coords)
    a large flat object like a table or desk.
    """
    surfaces   = _objects_of(tracked, "dining table", "desk", "bench", "bed", "couch")
    small_objs = _objects_of(tracked, "cup", "bottle", "bowl", "laptop",
                              "keyboard", "mouse", "book", "cell phone",
                              "remote", "vase", "clock")
    observations = []
    for obj in small_objs:
        for surf in surfaces:
            # Object bottom inside surface area, object not too large
            ox1, oy1, ox2, oy2 = obj.bbox
            sx1, sy1, sx2, sy2 = surf.bbox
            obj_bottom_y = oy2
            if (sx1 < obj.centre[0] < sx2 and
                    abs(obj_bottom_y - sy1) < config.CAMERA_HEIGHT * 0.1):
                observations.append(
                    f"a {obj.class_name} is on the {surf.class_name}"
                )
    return observations


def _rule_motion_narrative(tracked: List[TrackedObject]) -> List[str]:
    """
    Narrate significant object motion.
    'person-2 moved left', 'car-1 is moving right'
    """
    observations = []
    for t in tracked:
        if t.motion in ("moving left", "moving right", "moving up", "moving down"):
            observations.append(f"{_label(t)} is {t.motion}")
        elif t.motion == "appeared":
            observations.append(f"a {t.class_name} appeared in the scene")
    return observations


def _rule_zone_presence(tracked: List[TrackedObject]) -> List[str]:
    """
    Fallback: describe objects by zone.
    'a person is on the left', 'a dog is in the centre'
    """
    observations = []
    for t in tracked:
        if t.age < config.TRACKER_MIN_HITS:
            continue  # don't narrate unconfirmed tracks
        zone = t.zone
        if zone == "centre":
            observations.append(f"a {t.class_name} is in the centre")
        else:
            observations.append(f"a {t.class_name} is on the {zone}")
    return observations


# ── Scene Interpreter ─────────────────────────────────────────────────────────

# Rules in priority order — interaction rules fire before presence rules
_INTERACTION_RULES: List[Rule] = [
    _rule_person_on_laptop,
    _rule_person_on_phone,
    _rule_person_eating_drinking,
    _rule_person_watching_screen,
    _rule_person_reading,
    _rule_person_with_pet,
    _rule_object_on_surface,
]

_MOTION_RULES: List[Rule] = [
    _rule_motion_narrative,
]

_FALLBACK_RULES: List[Rule] = [
    _rule_zone_presence,
]


class SceneInterpreter:
    """
    Converts a list of TrackedObjects into spoken observations.

    Strategy
    --------
    1. Run interaction rules → collect all non-empty observations.
    2. Run motion rules      → append motion observations not already said.
    3. If nothing found yet, run fallback zone-presence rules.
    4. De-duplicate and cap at MAX_SCENE_OBSERVATIONS to keep sentences short.
    """

    def interpret(self, tracked: List[TrackedObject]) -> List[str]:
        if not tracked:
            return []

        seen: set[str] = set()
        observations: List[str] = []

        def _add(obs: List[str]) -> None:
            for o in obs:
                if o not in seen:
                    seen.add(o)
                    observations.append(o)

        # Interaction rules
        for rule in _INTERACTION_RULES:
            try:
                _add(rule(tracked))
            except Exception as exc:
                logger.debug("Scene rule %s raised: %s", rule.__name__, exc)

        # Motion rules (always run, appended after interactions)
        for rule in _MOTION_RULES:
            try:
                _add(rule(tracked))
            except Exception as exc:
                logger.debug("Motion rule %s raised: %s", rule.__name__, exc)

        # Fallback only if nothing else fired
        if not observations:
            for rule in _FALLBACK_RULES:
                try:
                    _add(rule(tracked))
                except Exception as exc:
                    logger.debug("Fallback rule %s raised: %s", rule.__name__, exc)

        # Cap length
        cap = getattr(config, "MAX_SCENE_OBSERVATIONS", 3)
        return observations[:cap]

    def to_sentence(self, observations: List[str]) -> str:
        """Join observations into a single spoken sentence."""
        if not observations:
            return ""
        if len(observations) == 1:
            return observations[0].capitalize() + "."
        body = "; ".join(o.capitalize() for o in observations[:-1])
        return f"{body}, and {observations[-1]}."
