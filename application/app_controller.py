
class AppController:

    def __init__(self):
        self.status = "STOPPED"

    def start(self):
        print("Initializing VisionSpeak...")
        self.status = "RUNNING"
        self.show_status()

    def stop(self):
        self.status = "STOPPED"
        print("VisionSpeak has stopped.")

    def show_status(self):
        print("VisionSpeak is running!")
        print(f"Application status: {self.status}")
