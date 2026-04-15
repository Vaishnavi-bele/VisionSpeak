"""
VisionSpeak Camera
Manages webcam capture via OpenCV.
"""

from __future__ import annotations

from typing import Optional

import cv2
import numpy as np

from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


class Camera:
    """
    Thin wrapper around cv2.VideoCapture.

    Usage:
        cam = Camera()
        cam.open()
        frame = cam.read_frame()   # returns BGR ndarray or None
        cam.show_frame(frame)
        cam.release()
    """

    def __init__(
        self,
        index: int = config.CAMERA_INDEX,
        width: int = config.CAMERA_WIDTH,
        height: int = config.CAMERA_HEIGHT,
        fps: int = config.CAMERA_FPS,
    ):
        self._index  = index
        self._width  = width
        self._height = height
        self._fps    = fps
        self._cap: Optional[cv2.VideoCapture] = None

    # ── Lifecycle ──────────────────────────────────────────────────────────────

    def open(self) -> bool:
        """Open the webcam. Returns True on success."""
        logger.info("Opening camera index %d …", self._index)
        self._cap = cv2.VideoCapture(self._index)

        if not self._cap.isOpened():
            logger.error("Could not open camera index %d.", self._index)
            return False

        self._cap.set(cv2.CAP_PROP_FRAME_WIDTH,  self._width)
        self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self._height)
        self._cap.set(cv2.CAP_PROP_FPS,          self._fps)

        actual_w = int(self._cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_h = int(self._cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        actual_f = self._cap.get(cv2.CAP_PROP_FPS)
        logger.info("Camera opened: %dx%d @ %.1f fps", actual_w, actual_h, actual_f)
        return True

    def release(self) -> None:
        """Release the camera and destroy all OpenCV windows."""
        if self._cap and self._cap.isOpened():
            self._cap.release()
            logger.info("Camera released.")
        cv2.destroyAllWindows()

    # ── Frame I/O ──────────────────────────────────────────────────────────────

    def read_frame(self) -> Optional[np.ndarray]:
        """
        Read one frame from the camera.
        Returns a BGR ndarray, or None if the read failed.
        """
        if not self._is_open():
            return None

        ret, frame = self._cap.read()
        if not ret or frame is None:
            logger.debug("Frame read failed (ret=%s).", ret)
            return None

        return frame

    def show_frame(self, frame: np.ndarray, title: str = config.WINDOW_TITLE) -> None:
        """Display a frame in an OpenCV window."""
        cv2.namedWindow(title, cv2.WINDOW_NORMAL)

        # 🔥 Make window large
        cv2.resizeWindow(title, 1280, 800)

        # Optional fullscreen (toggle)
        if config.SHOW_FULLSCREEN:
            cv2.setWindowProperty(
                title,
                cv2.WND_PROP_FULLSCREEN,
                cv2.WINDOW_FULLSCREEN
            )

        cv2.imshow(title, frame)

    def should_quit(self) -> bool:
        """
        Returns True if the user pressed 'q' or closed the window.
        Must be called after show_frame() for the key-wait to work.
        """
        key = cv2.waitKey(1) & 0xFF
        return key == ord("q")

    # ── Properties ─────────────────────────────────────────────────────────────

    @property
    def is_open(self) -> bool:
        return self._is_open()

    @property
    def resolution(self) -> tuple[int, int]:
        if not self._is_open():
            return (0, 0)
        w = int(self._cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(self._cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return (w, h)

    # ── Private ────────────────────────────────────────────────────────────────

    def _is_open(self) -> bool:
        return self._cap is not None and self._cap.isOpened()
