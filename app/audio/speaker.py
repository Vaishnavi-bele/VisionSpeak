"""
VisionSpeak Speaker
Text-to-speech output using pyttsx3 (offline) or gTTS (online).
"""

from __future__ import annotations

import threading
from typing import Optional

from app.utils.logger import get_logger
from app import config

logger = get_logger(__name__)


class Speaker:
    """
    Thread-safe TTS wrapper.

    Supports:
      - pyttsx3  — offline, no network required  (default)
      - gtts     — Google TTS, requires internet; plays via pygame

    The engine is initialised lazily on the first call to speak().
    """

    def __init__(self, engine: str = config.TTS_ENGINE):
        self._engine_name = engine.lower()
        self._engine = None
        self._lock = threading.Lock()
        self._speaking = False

    # ── Public API ─────────────────────────────────────────────────────────────

    def speak(self, text: str) -> None:
        """
        Speak *text* asynchronously (does not block the caller).
        If already speaking, the new text is queued by pyttsx3 / discarded for gTTS.
        """
        if not text:
            return
        thread = threading.Thread(target=self._speak_sync, args=(text,), daemon=True)
        thread.start()

    def stop(self) -> None:
        """Stop any ongoing speech and release resources."""
        with self._lock:
            if self._engine_name == "pyttsx3" and self._engine is not None:
                try:
                    self._engine.stop()
                except Exception:
                    pass
            self._engine = None
        logger.info("Speaker stopped.")

    # ── Private helpers ────────────────────────────────────────────────────────

    def _speak_sync(self, text: str) -> None:
        """Blocking TTS call — run inside a daemon thread."""
        with self._lock:
            if self._engine_name == "pyttsx3":
                self._speak_pyttsx3(text)
            elif self._engine_name == "gtts":
                self._speak_gtts(text)
            else:
                logger.warning("Unknown TTS engine: %s", self._engine_name)

    def _speak_pyttsx3(self, text: str) -> None:
        try:
            import pyttsx3

            if self._engine is None:
                self._engine = pyttsx3.init()
                self._engine.setProperty("rate",   config.TTS_RATE)
                self._engine.setProperty("volume", config.TTS_VOLUME)

                # Try to set voice gender
                voices = self._engine.getProperty("voices")
                gender = config.TTS_VOICE_GENDER.lower()
                for voice in voices:
                    if gender in voice.name.lower() or gender in voice.id.lower():
                        self._engine.setProperty("voice", voice.id)
                        break

                logger.info("pyttsx3 TTS engine initialised.")

            self._engine.say(text)
            self._engine.runAndWait()

        except ImportError:
            logger.error("pyttsx3 is not installed. Run: pip install pyttsx3")
        except Exception as exc:
            logger.exception("pyttsx3 error: %s", exc)

    def _speak_gtts(self, text: str) -> None:
        try:
            import io
            from gtts import gTTS
            import pygame

            tts = gTTS(text=text, lang="en", slow=False)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)

            pygame.mixer.init()
            pygame.mixer.music.load(fp, "mp3")
            pygame.mixer.music.play()

            # Wait until playback finishes
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)

        except ImportError:
            logger.error("gtts or pygame not installed. Run: pip install gtts pygame")
        except Exception as exc:
            logger.exception("gTTS error: %s", exc)
