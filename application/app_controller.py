import cv2
import time
import msvcrt
import torch

from vision_system.camera import Camera
from vision_system.object_detection import ObjectDetector
from vision_system.object_tracking import SortTracker
from vision_system.scene_interpreter import SceneInterpreter

from voice_system.audio_manager import AudioManager
from ai_intelligence.ai_assistant import AIAssistant
from learning_play.quiz import Quiz


class AppController:

    def __init__(self):

        self.status = "STOPPED"
        self.started_modules = []

        self.frame_count = 0
        self.fps = 0.0
        self.last_description = ""

        # Remember announced object categories.
        # This prevents repeated speech when SORT changes track IDs.
        self.announced_classes = set()

        self.device = (
            "0" if torch.cuda.is_available()
            else "cpu"
        )

        print("\n================================")
        print("       VISION SPEAK AI")
        print("================================")

        print("\nInitializing VisionSpeak...")

        if self.device == "0":

            print("\n[GPU] CUDA is available")
            print(
                f"[GPU] Device: "
                f"{torch.cuda.get_device_name(0)}"
            )
            print(
                f"[GPU] CUDA version: "
                f"{torch.version.cuda}"
            )

        else:

            print("\n[CPU] CUDA unavailable")
            print("[CPU] Using CPU inference")

        # -----------------------------------------
        # CAMERA
        # -----------------------------------------

        print("\n[STARTUP] Preparing camera...")

        self.camera = Camera()

        # -----------------------------------------
        # YOLO DETECTOR
        # -----------------------------------------

        print("[STARTUP] Loading YOLO detector...")

        detector_start = time.perf_counter()

        self.detector = ObjectDetector(
            model_path="yolov8n.pt",
            confidence=0.35,
            device=self.device,
            imgsz=320
        )

        print(
            f"[STARTUP] YOLO ready in "
            f"{time.perf_counter() - detector_start:.2f}s"
        )

        # -----------------------------------------
        # SORT TRACKER
        # -----------------------------------------

        self.tracker = SortTracker(
            max_age=5,
            min_hits=2,
            iou_threshold=0.3
        )

        # -----------------------------------------
        # OTHER MODULES
        # -----------------------------------------

        self.audio = AudioManager()
        self.ai = AIAssistant()
        self.learning = Quiz()

        # -----------------------------------------
        # SCENE INTERPRETER
        # -----------------------------------------

        self.scene_interpreter = SceneInterpreter()

        print("\n[STARTUP] All components prepared.")

    # =============================================
    # START APPLICATION
    # =============================================

    def start(self):

        startup_start = time.perf_counter()

        print("\nInitializing application modules...")

        try:

            # CAMERA

            camera_start = time.perf_counter()

            self.camera.start()
            self.started_modules.append(self.camera)

            print(
                f"[STARTUP] Camera started in "
                f"{time.perf_counter() - camera_start:.2f}s"
            )

            # AUDIO

            audio_start = time.perf_counter()

            self.audio.start()
            self.started_modules.append(self.audio)

            print(
                f"[STARTUP] Audio started in "
                f"{time.perf_counter() - audio_start:.2f}s"
            )

            # AI ASSISTANT

            ai_start = time.perf_counter()

            self.ai.start()
            self.started_modules.append(self.ai)

            print(
                f"[STARTUP] AI Assistant started in "
                f"{time.perf_counter() - ai_start:.2f}s"
            )

            # LEARNING MODULE

            learning_start = time.perf_counter()

            self.learning.start()
            self.started_modules.append(self.learning)

            print(
                f"[STARTUP] Learning started in "
                f"{time.perf_counter() - learning_start:.2f}s"
            )

            self.status = "RUNNING"

            print("\nVisionSpeak is running!")

            print("--------------------------------")
            print("Q       : Exit application")
            print("ESC     : Exit application")
            print("CTRL+C  : Exit application")
            print("--------------------------------")

            print(
                f"[STARTUP] Total startup time: "
                f"{time.perf_counter() - startup_start:.2f}s"
            )

            self.run_vision_loop()

        except KeyboardInterrupt:

            print("\nKeyboard interruption received.")

        except Exception as error:

            print(f"\nApplication error: {error}")

        finally:

            self.stop()

    # =============================================
    # GET SHORT AUDIO EXPLANATION
    # =============================================

    def build_short_audio_explanation(self, object_name):

        information = self.ai.knowledge.get_explanation(
            object_name
        )

        if not information["found"]:

            return information["short_description"]

        return (
            f"Hey! I see a {information['name']}. "
            f"{information['short_description']}"
        )

    # =============================================
    # ANNOUNCE NEW OBJECTS
    # =============================================

    def announce_new_objects(self, new_explanations):

        for item in new_explanations:

            object_name = item["class_name"].strip().lower()

            print("\n" + "=" * 45)
            print("VISION SPEAK - OBJECT DISCOVERED")
            print("=" * 45)

            print(f"Object: {item['class_name']}")

            # Preserve the complete explanation for the UI.
            print(
                f"Full explanation: {item['response']}"
            )

            # Announce this object category only once.
            if object_name in self.announced_classes:

                print(
                    f"[AUDIO] {object_name} already announced. "
                    "Skipping repeated announcement."
                )

                continue

            self.announced_classes.add(object_name)

            short_response = self.build_short_audio_explanation(
                item["class_name"]
            )

            print(f"Short audio: {short_response}")

            self.audio.speak(
                short_response,
                style="discovery"
            )

            print("=" * 45)

    # =============================================
    # MAIN VISION LOOP
    # =============================================

    def run_vision_loop(self):

        window_name = "VisionSpeak - AI Vision System"

        cv2.namedWindow(
            window_name,
            cv2.WINDOW_NORMAL
        )

        try:

            while self.status == "RUNNING":

                frame_start = time.perf_counter()

                # 1. CAMERA FRAME

                frame = self.camera.read_frame()

                if frame is None:
                    continue

                # 2. OBJECT DETECTION

                detections = self.detector.detect(frame)

                # 3. OBJECT TRACKING

                tracks = self.tracker.update(detections)

                # 4. SCENE INTERPRETATION

                scene = self.scene_interpreter.interpret(
                    tracks,
                    frame.shape
                )

                description = scene["description"]

                if description != self.last_description:

                    print("\nScene Understanding:")
                    print(description)

                    self.last_description = description

                # 5. AI EXPLANATIONS

                new_explanations = (
                    self.ai.explain_new_objects(scene)
                )

                self.announce_new_objects(
                    new_explanations
                )

                # 6. DRAW TRACKING BOXES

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

                # 7. FPS

                elapsed = (
                    time.perf_counter() - frame_start
                )

                self.fps = (
                    1.0 / elapsed
                    if elapsed > 0
                    else 0.0
                )

                self.frame_count += 1

                cv2.putText(
                    frame,
                    f"FPS: {self.fps:.2f}",
                    (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

                # 8. OBJECT COUNT

                cv2.putText(
                    frame,
                    f"Objects: {len(tracks)}",
                    (20, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

                # 9. COMPUTE DEVICE

                device_label = (
                    "GPU: MX130"
                    if self.device == "0"
                    else "CPU Mode"
                )

                cv2.putText(
                    frame,
                    device_label,
                    (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )

                # 10. SCENE DESCRIPTION

                display_text = description

                if len(display_text) > 65:

                    display_text = (
                        display_text[:62] + "..."
                    )

                cv2.putText(
                    frame,
                    display_text,
                    (20, frame.shape[0] - 25),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 255, 0),
                    2
                )

                # 11. DISPLAY FRAME

                cv2.imshow(
                    window_name,
                    frame
                )

                # 12. OPENCV KEYBOARD INPUT

                key = cv2.waitKeyEx(1)

                if key != -1:

                    key = key & 0xFF

                    if key in (
                        ord("q"),
                        ord("Q"),
                        27
                    ):

                        print("\nExit command received.")
                        break

                # 13. TERMINAL KEYBOARD INPUT

                if msvcrt.kbhit():

                    terminal_key = msvcrt.getwch()

                    if terminal_key.lower() == "q":

                        print(
                            "\nTerminal exit command received."
                        )

                        break

                # 14. WINDOW CLOSURE

                if cv2.getWindowProperty(
                    window_name,
                    cv2.WND_PROP_VISIBLE
                ) < 1:

                    print("\nCamera window closed.")
                    break

        finally:

            cv2.destroyAllWindows()

    # =============================================
    # STOP APPLICATION
    # =============================================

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

    # =============================================
    # CLEANUP MODULES
    # =============================================

    def cleanup(self):

        for module in reversed(self.started_modules):

            try:

                module.stop()

            except Exception as error:

                print(
                    f"Cleanup failed: {error}"
                )

        self.started_modules.clear()
