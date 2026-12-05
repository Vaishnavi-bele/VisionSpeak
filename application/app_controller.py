from vision_system.camera import Camera
from voice_system.audio_manager import AudioManager
from ai_intelligence.ai_assistant import AIAssistant
from learning_play.quiz import Quiz
class AppController:

    def __init__(self):
        self.status = "STOPPED"

        self.camera = Camera()
        self.audio = AudioManager()
        self.ai = AIAssistant()
        self.learning = Quiz()

        self.started_modules = []

    def start(self):
        print("Initializing VisionSpeak...")

        try:
            self.camera.start()
            self.started_modules.append(self.camera)

            self.audio.start()
            self.started_modules.append(self.audio)

            self.ai.start()
            self.started_modules.append(self.ai)

            self.learning.start()
            self.started_modules.append(self.learning)

            self.status = "RUNNING"
            self.show_status()

        except Exception as error:
            print(f"Startup failed: {error}")

            self.cleanup()
            self.status = "STOPPED"

    def stop(self):
        if self.status == "STOPPED" and not self.started_modules:
            print("VisionSpeak is already stopped.")
            return

        self.cleanup()
        self.status = "STOPPED"

        print("VisionSpeak has stopped.")

    def show_status(self):
        print("VisionSpeak is running!")
        print(f"Application status: {self.status}")
        
    def cleanup(self):
        for module in reversed(self.started_modules):
            try:
                module.stop()

            except Exception as error:
                print(f"Cleanup failed: {error}")

        self.started_modules.clear()
