
import cv2
import time
import msvcrt

from vision_system.camera import Camera
from vision_system.object_detection import ObjectDetector
from vision_system.object_tracking import SortTracker

from voice_system.audio_manager import AudioManager
from ai_intelligence.ai_assistant import AIAssistant
from learning_play.quiz import Quiz


class AppController:

    def __init__(self):

        self.status = "STOPPED"

        self.camera = Camera()

        self.detector = ObjectDetector(
            model_path="yolov8n.pt",
            confidence=0.35,
            device="cpu",
            imgsz=320
        )

        self.tracker = SortTracker(
            max_age=5,
            min_hits=2,
            iou_threshold=0.3
        )

        self.audio = AudioManager()
        self.ai = AIAssistant()
        self.learning = Quiz()

        self.started_modules = []

    # -----------------------------------------
    # START APPLICATION
    # -----------------------------------------

    def start(self):

        print("\n================================")
        print("       VISION SPEAK AI")
        print("================================")

        print("\nInitializing VisionSpeak...")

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

            self.run_vision_loop()

        except KeyboardInterrupt:

            print("\nKeyboard interruption received.")

        except Exception as error:

            print(f"\nApplication error: {error}")

        finally:

            self.stop()

    # -----------------------------------------
    # MAIN VISION LOOP
    # -----------------------------------------

    def run_vision_loop(self):

        window_name = "VisionSpeak - AI Vision System"

        print("\nVisionSpeak is running!")
        print("--------------------------------")
        print("Q       : Exit application")
        print("ESC     : Exit application")
        print("CTRL+C  : Exit application")
        print("--------------------------------")

        cv2.namedWindow(
            window_name,
            cv2.WINDOW_NORMAL
        )

        try:

            while self.status == "RUNNING":

                start_time = time.perf_counter()

                # 1. Capture camera frame
                frame = self.camera.read_frame()

                # 2. Detect objects using YOLO
                detections = self.detector.detect(frame)

                # 3. Track detected objects using SORT
                tracks = self.tracker.update(detections)

                # 4. Draw tracking information
                for track in tracks:

                    x1, y1, x2, y2 = map(
                        int,
                        track.box
                    )

                    label = (
                        f"{track.class_name} "
                        f"ID: {track.track_id}"
                    )

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        label,
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

                # 5. Calculate FPS
                elapsed = (
                    time.perf_counter() - start_time
                )

                fps = (
                    1 / elapsed
                    if elapsed > 0
                    else 0
                )

                # 6. Display FPS
                cv2.putText(
                    frame,
                    f"FPS: {fps:.2f}",
                    (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

                # 7. Display object count
                cv2.putText(
                    frame,
                    f"Objects: {len(tracks)}",
                    (20, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

                # 8. Display camera frame
                cv2.imshow(
                    window_name,
                    frame
                )

                # 9. Check OpenCV keyboard input
                key = cv2.waitKeyEx(10)

                if key != -1:

                    key = key & 0xFF

                    if key in (
                        ord("q"),
                        ord("Q"),
                        27
                    ):

                        print(
                            "\nExit command received."
                        )

                        break

                # 10. Check Windows terminal keyboard input
                if msvcrt.kbhit():

                    terminal_key = msvcrt.getwch()

                    if terminal_key.lower() == "q":

                        print(
                            "\nTerminal exit command received."
                        )

                        break

                # 11. Check if OpenCV window was closed
                if (
                    cv2.getWindowProperty(
                        window_name,
                        cv2.WND_PROP_VISIBLE
                    ) < 1
                ):

                    print(
                        "\nCamera window closed."
                    )

                    break

        finally:

            cv2.destroyAllWindows()

    # -----------------------------------------
    # STOP APPLICATION
    # -----------------------------------------

    def stop(self):

        if (
            self.status == "STOPPED"
            and not self.started_modules
        ):

            return

        print("\nStopping VisionSpeak...")

        self.status = "STOPPED"

        self.cleanup()

        cv2.destroyAllWindows()

        print("\nVisionSpeak has stopped.")

    # -----------------------------------------
    # CLEANUP MODULES
    # -----------------------------------------

    def cleanup(self):

        for module in reversed(
            self.started_modules
        ):

            try:

                module.stop()

            except Exception as error:

                print(
                    f"Cleanup failed: {error}"
                )

        self.started_modules.clear()
