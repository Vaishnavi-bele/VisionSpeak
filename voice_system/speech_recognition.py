import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

class SpeechRecorder:

    def __init__(self, device=2, sample_rate=16000):
        self.device = device
        self.sample_rate = sample_rate

    def record(self, duration=5):
        print("Listening... Speak now!")

        recording = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            device=self.device
        )

        sd.wait()

        recording = np.squeeze(recording)

        print("Recording completed.")

        return recording

    def save_audio(self, recording, filename="datasets/user_question.wav"):
        audio = np.clip(recording, -1.0, 1.0)
        audio = (audio * 32767).astype(np.int16)

        write(
            filename,
            self.sample_rate,
            audio
        )

        print(f"Audio saved: {filename}")
