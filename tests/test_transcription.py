from voice_system.transcriber import SpeechToText

transcriber = SpeechToText(model_size="base")

result = transcriber.transcribe(
    "datasets/user_question.wav"
)

print("\nRecognized Speech:")
print(result)