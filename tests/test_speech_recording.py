from voice_system.speech_recognition import SpeechRecorder

recorder = SpeechRecorder(device=2)

print("Get ready to speak!")

audio = recorder.record(duration=5)

recorder.save_audio(audio)

print("Microphone test completed.")
