import asyncio
import os
import queue
import tempfile
import threading

import edge_tts
import sounddevice as sd
import soundfile as sf
class AudioManager:

    def __init__(
        self,
        voice="en-US-AvaNeural",
        rate="+0%",
        volume="+0%"
    ):

        self.voice = voice
        self.rate = rate
        self.volume = volume

        self.speech_queue = queue.Queue()
        self.shutdown_event = threading.Event()

        self.worker_thread = None

        self.speaking_styles = {
            "discovery": {
                "rate": "+5%",
                "pitch": "+12Hz",
                "volume": "+0%"
            },
            "explanation": {
                "rate": "-5%",
                "pitch": "+4Hz",
                "volume": "+0%"
            },
            "encouragement": {
                "rate": "+8%",
                "pitch": "+15Hz",
                "volume": "+0%"
            }
        }

    # -----------------------------------------
    # START AUDIO SYSTEM
    # -----------------------------------------

    def start(self):

        if (
            self.worker_thread
            and self.worker_thread.is_alive()
        ):
            return

        self.shutdown_event.clear()

        self.worker_thread = threading.Thread(
            target=self._speech_worker,
            daemon=True
        )

        self.worker_thread.start()

        print("Audio system initialized.")

    # -----------------------------------------
    # ADD SPEECH TO QUEUE
    # -----------------------------------------

    def speak(self, text, style="explanation"):

        if not isinstance(text, str) or not text.strip():
            print("Nothing to speak.")
            return

        if style not in self.speaking_styles:
            style = "explanation"

        if self.shutdown_event.is_set():
            return

        self.speech_queue.put(
            (text.strip(), style)
        )

        print("[AUDIO] Explanation added to speech queue.")

    # -----------------------------------------
    # BACKGROUND SPEECH WORKER
    # -----------------------------------------

    def _speech_worker(self):

        while not self.shutdown_event.is_set():

            try:

                item = self.speech_queue.get(
                    timeout=0.2
                )

            except queue.Empty:
                continue

            if item is None:
                break

            text, style = item

            try:

                self._generate_and_play(
                    text,
                    style
                )

            except Exception as error:

                if not self.shutdown_event.is_set():
                    print(f"[AUDIO] Speech error: {error}")

            finally:

                self.speech_queue.task_done()

    # -----------------------------------------
    # GENERATE AND PLAY SPEECH
    # -----------------------------------------

    def _generate_and_play(self, text, style):

        temp_path = None

        try:

            with tempfile.NamedTemporaryFile(
                suffix=".mp3",
                delete=False
            ) as temp_file:

                temp_path = temp_file.name

            asyncio.run(
                self._generate_speech(
                    text,
                    temp_path,
                    style
                )
            )

            if self.shutdown_event.is_set():
                return

            audio_data, sample_rate = sf.read(
                temp_path,
                dtype="float32"
            )

            if self.shutdown_event.is_set():
                return

            print("[AUDIO] Speech generated successfully.")
            print("[AUDIO] Starting playback...")

            sd.play(
                audio_data,
                sample_rate,
                blocking=False
            )

            while (
                not self.shutdown_event.is_set()
                and sd.get_stream().active
            ):
                sd.sleep(100)

            print("[AUDIO] Playback completed.")

        finally:

            if self.shutdown_event.is_set():
                sd.stop()

            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    # -----------------------------------------
    # EDGE TTS GENERATION
    # -----------------------------------------

    async def _generate_speech(
        self,
        text,
        output_path,
        style
    ):

        settings = self.speaking_styles[style]

        communicator = edge_tts.Communicate(
            text,
            self.voice,
            rate=settings["rate"],
            volume=settings["volume"],
            pitch=settings["pitch"]
        )

        await communicator.save(output_path)

    # -----------------------------------------
    # STOP AUDIO SYSTEM
    # -----------------------------------------

    def stop(self):

        if self.shutdown_event.is_set():
            return

        print("[AUDIO] Stopping audio system...")

        self.shutdown_event.set()

        sd.stop()

        self.speech_queue.put(None)

        if (
            self.worker_thread
            and self.worker_thread.is_alive()
            and self.worker_thread != threading.current_thread()
        ):

            self.worker_thread.join(timeout=5)

        print("[AUDIO] Audio system stopped.")

    def shutdown(self):
        self.stop()
