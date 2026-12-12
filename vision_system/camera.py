import cv2
import time
class Camera:

    def __init__(
        self,
        camera_index=0,
        width=640,
        height=480
    ):

        self.camera = None

        self.camera_index = camera_index
        self.width = width
        self.height = height

        self.backend_name = "Unknown"

    # -----------------------------------------
    # INITIALIZE CAMERA
    # -----------------------------------------

    def start(self):

        if self.camera is not None:
            return

        backends = [
            ("DirectShow", cv2.CAP_DSHOW),
            ("Media Foundation", cv2.CAP_MSMF),
            ("Default", cv2.CAP_ANY)
        ]

        for backend_name, backend in backends:

            print(
                f"[CAMERA] Trying {backend_name}..."
            )

            cap = cv2.VideoCapture(
                self.camera_index,
                backend
            )

            if not cap.isOpened():

                cap.release()
                continue

            # Request camera resolution
            cap.set(
                cv2.CAP_PROP_FRAME_WIDTH,
                self.width
            )

            cap.set(
                cv2.CAP_PROP_FRAME_HEIGHT,
                self.height
            )

            # Allow camera to initialize
            time.sleep(0.3)

            # Verify actual frame capture
            success = False

            for _ in range(10):

                ret, frame = cap.read()

                if (
                    ret
                    and frame is not None
                    and frame.size > 0
                ):

                    success = True
                    break

                time.sleep(0.1)

            if success:

                self.camera = cap
                self.backend_name = backend_name

                actual_height, actual_width = (
                    frame.shape[:2]
                )

                print(
                    "\n[CAMERA] Camera initialized successfully."
                )

                print(
                    f"[CAMERA] Backend: {backend_name}"
                )

                print(
                    f"[CAMERA] Resolution: "
                    f"{actual_width}x{actual_height}"
                )

                print(
                    f"[CAMERA] Camera index: "
                    f"{self.camera_index}"
                )

                return

            cap.release()

        raise RuntimeError(
            "Could not capture valid frames from the camera. "
            "Check camera permissions, camera index and "
            "whether another application is using the webcam."
        )

    # -----------------------------------------
    # CAPTURE FRAME
    # -----------------------------------------

    def read_frame(self):

        if self.camera is None:
            raise RuntimeError(
                "Camera is not initialized."
            )

        success, frame = self.camera.read()

        if (
            not success
            or frame is None
            or frame.size == 0
        ):

            raise RuntimeError(
                "Camera opened but failed to provide a valid frame."
            )

        return frame

    # -----------------------------------------
    # GENERATE FRAMES CONTINUOUSLY
    # -----------------------------------------

    def get_frames(self):

        if self.camera is None:
            raise RuntimeError(
                "Camera is not initialized."
            )

        while self.camera is not None:

            try:

                frame = self.read_frame()

                yield frame

            except RuntimeError:

                break

    # -----------------------------------------
    # RESIZE IMAGE
    # -----------------------------------------

    def resize_frame(
        self,
        frame,
        width=320,
        height=240
    ):

        return cv2.resize(
            frame,
            (width, height)
        )

    # -----------------------------------------
    # CONVERT BGR TO RGB
    # -----------------------------------------

    def convert_to_rgb(self, frame):

        return cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

    # -----------------------------------------
    # NORMALIZE IMAGE
    # -----------------------------------------

    def normalize_frame(self, frame):

        return frame.astype("float32") / 255.0

    # -----------------------------------------
    # COMPLETE PREPROCESSING PIPELINE
    # -----------------------------------------

    def preprocess_frame(
        self,
        frame,
        width=320,
        height=240
    ):

        resized_frame = self.resize_frame(
            frame,
            width,
            height
        )

        rgb_frame = self.convert_to_rgb(
            resized_frame
        )

        normalized_frame = self.normalize_frame(
            rgb_frame
        )

        return normalized_frame

    # -----------------------------------------
    # STOP CAMERA
    # -----------------------------------------

    def stop(self):

        if self.camera is not None:

            self.camera.release()
            self.camera = None

        print("[CAMERA] Camera released.")
