import cv2
class Camera:

    def __init__(self):
        self.camera = None

    # Initialize camera
    def start(self):
        self.camera = cv2.VideoCapture(0)

        if not self.camera.isOpened():
            self.camera.release()
            self.camera = None
            raise RuntimeError("Could not access camera.")

        print("Camera system initialized.")

    # Release camera
    def stop(self):
        if self.camera is not None:
            self.camera.release()
            self.camera = None

        print("Camera system stopped.")

    # Capture a single frame
    def read_frame(self):
        if self.camera is None:
            raise RuntimeError("Camera is not initialized.")
        success, frame = self.camera.read()
        if not success:
            raise RuntimeError("Failed to capture frame.")
        return frame

    # Generate frames continuously
    def get_frames(self):
        if self.camera is None:
            raise RuntimeError("Camera is not initialized.")
        while True:
            success, frame = self.camera.read()
            if not success:
                break
            yield frame

    # Resize image
    def resize_frame(self, frame, width=320, height=240):
        resized_frame = cv2.resize(
            frame,
            (width, height)
        )
        return resized_frame

    # Convert BGR to RGB
    def convert_to_rgb(self, frame):
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )
        return rgb_frame

    # Normalize image
    def normalize_frame(self, frame):
        normalized_frame = frame.astype("float32") / 255.0
        return normalized_frame

    # Complete preprocessing pipeline
    def preprocess_frame(self, frame, width=320, height=240):
        resized_frame = self.resize_frame(
            frame,
            width,
            height
        )
        rgb_frame = self.convert_to_rgb(resized_frame)
        normalized_frame = self.normalize_frame(rgb_frame)
        return normalized_frame
