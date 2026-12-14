import sounddevice as sd
import soundfile as sf

audio, sample_rate = sf.read("datasets/user_question.wav")

print("Playing your recorded voice...")
sd.play(audio, sample_rate)
sd.wait()

print("Playback completed.")