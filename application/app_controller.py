from vision_system.camera import Camera
class AppController:

    def __init__(self):
        self.status = "STOPPED"
        self.camera = Camera()

    def start(self):
        print("Initializing VisionSpeak...")

        self.status = "RUNNING"

        self.camera.start()

        self.show_status()

    def stop(self):
        self.camera.stop()

        self.status = "STOPPED"

        print("VisionSpeak has stopped.")

    def show_status(self):
        print("VisionSpeak is running!")
        print(f"Application status: {self.status}")
