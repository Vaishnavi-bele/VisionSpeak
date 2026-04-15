"""
VisionSpeak Detection Formatter
Converts a list of Detection objects into natural-language sentences.
"""

from __future__ import annotations

from collections import Counter
from typing import List

from app.vision.detector import Detection
from app.utils.logger import get_logger

logger = get_logger(__name__)

# Articles & irregular plurals
_ARTICLES = {
    "a": {"a", "e", "i", "o", "u"},  # vowel-initial → "an"
}

_IRREGULAR_PLURALS: dict[str, str] = {
    "person": "people",
    "mouse":  "mice",
    "knife":  "knives",
    "leaf":   "leaves",
    "shelf":  "shelves",
}


def _article(word: str) -> str:
    return "an" if word[0].lower() in _ARTICLES["a"] else "a"


def _pluralise(word: str, count: int) -> str:
    if count == 1:
        return word
    if word in _IRREGULAR_PLURALS:
        return _IRREGULAR_PLURALS[word]
    # Basic English rules
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return word + "es"
    if word.endswith("y") and word[-2] not in "aeiou":
        return word[:-1] + "ies"
    return word + "s"


def _count_phrase(name: str, count: int) -> str:
    if count == 1:
        return f"{_article(name)} {name}"
    return f"{count} {_pluralise(name, count)}"


class DetectionFormatter:
    """
    Turns a list of Detection objects into a readable spoken sentence.

    Examples
    --------
    - [person, person, dog]  → "I can see 2 people and a dog."
    - [car]                  → "I can see a car."
    - [bottle, cup, bottle]  → "I can see 2 bottles and a cup."
    - []                     → ""
    """

    def format(self, detections: List[Detection]) -> str:
        if not detections:
            return ""

        # Count occurrences of each class
        counts: Counter[str] = Counter(d.class_name for d in detections)

        # Build individual phrases, most-frequent first
        phrases = [
            _count_phrase(name, count)
            for name, count in counts.most_common()
        ]

        if len(phrases) == 1:
            body = phrases[0]
        elif len(phrases) == 2:
            body = f"{phrases[0]} and {phrases[1]}"
        else:
            body = ", ".join(phrases[:-1]) + f", and {phrases[-1]}"

        sentence = f"I can see {body}."
        logger.debug("Formatted sentence: %s", sentence)
        return sentence

    def format_brief(self, detections: List[Detection]) -> str:
        """
        Returns a compact comma-separated list of class names.
        Useful for logging or UI overlays.
        """
        if not detections:
            return "nothing detected"
        counts: Counter[str] = Counter(d.class_name for d in detections)
        return ", ".join(
            f"{count}x {name}" if count > 1 else name
            for name, count in counts.most_common()
        )
