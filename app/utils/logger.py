"""
VisionSpeak Logger
Provides a consistent, configured logger for all modules.
"""

from __future__ import annotations

import logging
import logging.handlers
import os
from typing import Optional


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """
    Return a logger for *name*.

    On the first call the root 'visionspeak' logger is configured with:
      - a StreamHandler (coloured, console)
      - an optional RotatingFileHandler (if LOG_TO_FILE is True)

    Subsequent calls just return the named child logger.
    """
    # Import here to avoid circular imports at module level
    from app import config

    root_name = "visionspeak"
    root_logger = logging.getLogger(root_name)

    # Only configure once
    if not root_logger.handlers:
        log_level = getattr(logging, (level or config.LOG_LEVEL).upper(), logging.INFO)
        root_logger.setLevel(log_level)

        fmt = logging.Formatter(
            fmt="%(asctime)s [%(levelname)-8s] %(name)s — %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Console handler
        console = logging.StreamHandler()
        console.setFormatter(_ColouredFormatter(fmt._fmt, fmt.datefmt))
        root_logger.addHandler(console)

        # File handler (optional)
        if config.LOG_TO_FILE:
            os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
            file_handler = logging.handlers.RotatingFileHandler(
                config.LOG_FILE,
                maxBytes=config.LOG_MAX_BYTES,
                backupCount=config.LOG_BACKUP_COUNT,
                encoding="utf-8",
            )
            file_handler.setFormatter(fmt)
            root_logger.addHandler(file_handler)

    return logging.getLogger(f"{root_name}.{name}")


# ── Coloured console formatter ─────────────────────────────────────────────────

_LEVEL_COLOURS = {
    "DEBUG":    "\033[36m",   # Cyan
    "INFO":     "\033[32m",   # Green
    "WARNING":  "\033[33m",   # Yellow
    "ERROR":    "\033[31m",   # Red
    "CRITICAL": "\033[35m",   # Magenta
}
_RESET = "\033[0m"


class _ColouredFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        colour = _LEVEL_COLOURS.get(record.levelname, "")
        record.levelname = f"{colour}{record.levelname}{_RESET}"
        return super().format(record)
