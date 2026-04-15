"""
VisionSpeak Helpers
Miscellaneous utility functions used across the application.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path
from typing import Optional

from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


# ── Directory setup ────────────────────────────────────────────────────────────

def ensure_dirs() -> None:
    """Create required directories if they don't already exist."""
    dirs = [
        config.MODELS_DIR,
        config.LOGS_DIR,
    ]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
    logger.debug("Required directories verified.")


# ── Model download ─────────────────────────────────────────────────────────────

def download_model_if_missing(model_path: str) -> bool:
    """
    If the YOLO model file is missing, attempt to download it via
    the ultralytics auto-download mechanism by instantiating YOLO
    with just the model name (e.g. 'yolov8n.pt').

    Returns True if the model is available (or was downloaded), False otherwise.
    """
    if os.path.exists(model_path):
        logger.debug("Model found at %s.", model_path)
        return True

    model_name = Path(model_path).name
    logger.info(
        "Model not found at %s — attempting to download '%s' via ultralytics …",
        model_path, model_name,
    )

    try:
        from ultralytics import YOLO
        model = YOLO(model_name)          # downloads to ultralytics cache
        # Copy/move to our models/ directory
        import shutil
        cache_path = _find_ultralytics_cache(model_name)
        if cache_path and os.path.exists(cache_path):
            os.makedirs(os.path.dirname(model_path), exist_ok=True)
            shutil.copy2(cache_path, model_path)
            logger.info("Model saved to %s.", model_path)
            return True
        else:
            logger.warning(
                "Could not locate downloaded model. "
                "Please copy %s to %s manually.", model_name, model_path,
            )
            return False
    except ImportError:
        logger.error("ultralytics not installed — cannot auto-download model.")
        return False
    except Exception as exc:
        logger.exception("Model download failed: %s", exc)
        return False


def _find_ultralytics_cache(model_name: str) -> Optional[str]:
    """Return the path where ultralytics caches downloaded models."""
    home = Path.home()
    candidates = [
        home / ".cache" / "ultralytics" / model_name,
        home / "ultralytics" / model_name,
        Path(model_name),                  # current working directory
    ]
    for p in candidates:
        if p.exists():
            return str(p)
    return None


# ── Timing utilities ───────────────────────────────────────────────────────────

class FPSCounter:
    """
    Simple rolling-average FPS counter.

    Usage:
        fps = FPSCounter(window=30)
        while True:
            fps.tick()
            print(fps.fps)
    """

    def __init__(self, window: int = 30):
        self._window = window
        self._timestamps: list[float] = []

    def tick(self) -> None:
        now = time.perf_counter()
        self._timestamps.append(now)
        if len(self._timestamps) > self._window:
            self._timestamps.pop(0)

    @property
    def fps(self) -> float:
        if len(self._timestamps) < 2:
            return 0.0
        elapsed = self._timestamps[-1] - self._timestamps[0]
        return (len(self._timestamps) - 1) / elapsed if elapsed > 0 else 0.0


# ── Misc ───────────────────────────────────────────────────────────────────────

def clamp(value: float, lo: float, hi: float) -> float:
    """Clamp *value* to the range [lo, hi]."""
    return max(lo, min(hi, value))


def python_version_check(major: int = 3, minor: int = 8) -> None:
    """Exit with a friendly message if Python version is too old."""
    if sys.version_info < (major, minor):
        print(
            f"VisionSpeak requires Python {major}.{minor}+. "
            f"You are running {sys.version}. Please upgrade."
        )
        sys.exit(1)
