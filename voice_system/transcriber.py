from faster_whisper import WhisperModel

class SpeechToText:

    def __init__(self, model_size="tiny"):
        print("Loading speech recognition model...")

        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )

        print("Speech recognition model loaded.")

    def transcribe(self, audio_path):
        segments, info = self.model.transcribe(
            audio_path,
            language="en",
            beam_size=5,
            best_of=5,
            temperature=0,
            vad_filter=False,
            initial_prompt=(
                "VisionSpeak is an educational AI assistant for children. "
                "The speaker may ask questions about butterflies, animals, "
                "plants, objects and nature."
            )
        )

        segments = list(segments)

        print("Detected language:", info.language)
        print("Segments detected:", len(segments))

        text = " ".join(
            segment.text.strip()
            for segment in segments
        )

        return text