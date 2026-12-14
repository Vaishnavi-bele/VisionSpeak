from voice_system.audio_manager import AudioManager

audio = AudioManager()

try:
    audio.start()

    print("\n1. DISCOVERY VOICE")
    audio.speak(
        "Wow! Look what we discovered! "
        "That's a beautiful butterfly!",
        style="discovery"
    )
    audio._playback_thread.join()

    print("\n2. EXPLANATION VOICE")
    audio.speak(
        "A butterfly is an insect. "
        "It has two pairs of colourful wings.",
        style="explanation"
    )
    audio._playback_thread.join()

    print("\n3. ENCOURAGEMENT VOICE")
    audio.speak(
        "Amazing work! You are learning something new. "
        "Keep exploring!",
        style="encouragement"
    )
    audio._playback_thread.join()

finally:
    audio.shutdown()
