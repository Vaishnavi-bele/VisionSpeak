import time
import threading
import cv2

from PySide6.QtCore import QThread, Signal

from application.app_controller import AppController

class StartupWorker(QThread):

    # Startup signals
    startup_progress = Signal(str)
    startup_ready = Signal(object)
    startup_failed = Signal(str)

    # Vision signals
    frame_ready = Signal(object)
    object_detected = Signal(str, str, str, str)
    speech_requested = Signal(str)
    error_occurred = Signal(str)

    # Detection lifecycle signals
    detection_started = Signal()
    detection_stopped = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.controller = None

        self._detection_event = threading.Event()
        self._shutdown_event = threading.Event()

        self._started_modules = []

    # =========================================
    # START DETECTION
    # =========================================

    def start_vision(self):

        if not self.isRunning():
            return

        if self._shutdown_event.is_set():
            return

        self._detection_event.set()

    # =========================================
    # STOP DETECTION WITHOUT CLOSING CAMERA
    # =========================================

    def stop_detection(self):

        if self._detection_event.is_set():

            self._detection_event.clear()

    # =========================================
    # SHUTDOWN APPLICATION WORKER
    # =========================================

    def stop(self):

        self._shutdown_event.set()
        self._detection_event.set()

        self.requestInterruption()

    # =========================================
    # STARTUP
    # =========================================

    def run(self):

        try:

            self.startup_progress.emit(
                "Preparing the AI model..."
            )

            # Construct controller inside worker thread.
            # YOLO model initialization happens here.
            self.controller = AppController()

            self.startup_progress.emit(
                "Preparing audio system..."
            )

            self.controller.audio.start()
            self._started_modules.append(
                self.controller.audio
            )

            self.startup_progress.emit(
                "Preparing artificial intelligence..."
            )

            self.controller.ai.start()
            self._started_modules.append(
                self.controller.ai
            )

            self.startup_progress.emit(
                "Opening your camera..."
            )

            # Camera is opened once and remains owned
            # by this worker thread.
            self.controller.camera.start()

            self._started_modules.append(
                self.controller.camera
            )

            self.controller.status = "READY"

            # =================================
            # WELCOME GREETING
            # =================================

            self.startup_progress.emit(
                "Getting your welcome message ready..."
            )

            greeting = (
                "Hello, explorer! Welcome to VisionSpeak! "
                "I'm so happy you're here. "
                "Let's discover the wonderful things around us. "
                "Press Start Exploring when you're ready, "
                "and I'll tell you all about what we find!"
            )

            self.controller.audio.speak(
                greeting,
                style="encouragement"
            )

            # Wait for the speech queue to finish.
            # This happens in the worker thread,
            # never in the GUI thread.
            speech_queue = self.controller.audio.speech_queue

            speech_timeout = time.monotonic() + 60

            while (
                speech_queue.unfinished_tasks > 0
                and time.monotonic() < speech_timeout
                and not self._shutdown_event.is_set()
            ):

                self.msleep(100)

            if self._shutdown_event.is_set():
                return

            self.startup_progress.emit(
                "Your discovery adventure is ready!"
            )

            # Tell the application that startup and
            # the welcome greeting have completed.
            self.startup_ready.emit(self.controller)

            print(
                "\n[STARTUP] VisionSpeak is ready."
            )

            # =================================
            # PERSISTENT WORKER LOOP
            # =================================

            while (
                not self._shutdown_event.is_set()
                and not self.isInterruptionRequested()
            ):

                # Wait here while detection is paused.
                if not self._detection_event.wait(
                    timeout=0.1
                ):
                    continue

                if self._shutdown_event.is_set():
                    break

                self.controller.status = "RUNNING"

                self.detection_started.emit()

                # Process frames until Stop is requested.
                while (
                    self._detection_event.is_set()
                    and not self._shutdown_event.is_set()
                    and not self.isInterruptionRequested()
                ):

                    try:

                        self.process_frame()

                    except Exception as error:

                        self._detection_event.clear()

                        self.controller.status = "READY"

                        self.error_occurred.emit(
                            str(error)
                        )

                        break

                if not self._shutdown_event.is_set():

                    self.controller.status = "READY"

                    self.detection_stopped.emit()

            print(
                "\n[WORKER] Shutdown requested."
            )

        except Exception as error:

            message = str(error)

            print(
                f"\n[STARTUP ERROR] {message}"
            )

            if self.controller is None:
                self.startup_failed.emit(message)
            else:
                self.error_occurred.emit(message)

        finally:

            self.cleanup()

    # =========================================
    # PROCESS ONE CAMERA FRAME
    # =========================================

    def process_frame(self):

        frame_start = time.perf_counter()

        # 1. Capture frame
        frame = self.controller.camera.read_frame()

        if frame is None:
            self.msleep(10)
            return

        # 2. Object detection
        detections = (
            self.controller.detector.detect(frame)
        )

        # 3. Object tracking
        tracks = (
            self.controller.tracker.update(detections)
        )

        # 4. Scene interpretation
        scene = (
            self.controller.scene_interpreter.interpret(
                tracks,
                frame.shape
            )
        )

        # 5. Get visible objects
        visible_objects = scene.get(
            "visible_objects",
            scene.get("objects", [])
        )

        description_map = {}

        for obj in visible_objects:

            track_id = obj["track_id"]
            name = obj["class_name"]

            information = (
                self.controller.ai.explain_object(name)
            )

            description_map[track_id] = {
                "short_description": information.get(
                    "short_description",
                    f"I can see a {name}."
                )
            }

        # 6. Explain newly discovered objects
        new_explanations = (
            self.controller.ai.explain_new_objects(scene)
        )

        for item in new_explanations:

            name = item["class_name"]
            information = item["information"]

            category = information.get(
                "category",
                "Unknown"
            )

            short_description = information.get(
                "short_description",
                f"I can see a {name}."
            )

            if information.get("found"):

                full_description = (
                    f"What it is:\n"
                    f"{information.get('description', '')}\n\n"
                    f"Why it is useful:\n"
                    f"{information.get('purpose', '')}\n\n"
                    f"Did you know?\n"
                    f"{information.get('fun_fact', '')}"
                )

            else:

                full_description = information.get(
                    "description",
                    f"I discovered a {name}!"
                )

            self.object_detected.emit(
                name,
                category,
                short_description,
                full_description
            )

            self.speech_requested.emit(
                item["response"]
            )

        # 7. Draw bounding boxes and descriptions
        frame_height, frame_width = frame.shape[:2]

        for track in tracks:

            x1, y1, x2, y2 = map(
                int,
                track.box
            )

            x1 = max(0, min(x1, frame_width - 1))
            y1 = max(0, min(y1, frame_height - 1))
            x2 = max(0, min(x2, frame_width - 1))
            y2 = max(0, min(y2, frame_height - 1))

            track_id = track.track_id
            name = track.class_name

            details = description_map.get(
                track_id,
                {}
            )

            short_label = details.get(
                "short_description",
                f"I can see a {name}."
            )

            short_label = short_label.replace(
                "\n",
                " "
            )

            if len(short_label) > 55:
                short_label = short_label[:52] + "..."

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (40, 180, 80),
                2
            )

            cv2.putText(
                frame,
                f"{name} #{track_id}",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (40, 180, 80),
                2,
                cv2.LINE_AA
            )

            description_y = min(
                y2 + 22,
                frame_height - 10
            )

            cv2.putText(
                frame,
                short_label,
                (x1, description_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.42,
                (255, 255, 255),
                1,
                cv2.LINE_AA
            )

        # 8. Object count
        cv2.putText(
            frame,
            f"Objects discovered: {len(visible_objects)}",
            (15, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (40, 180, 80),
            2,
            cv2.LINE_AA
        )

        # 9. FPS
        elapsed = time.perf_counter() - frame_start

        fps = 1.0 / elapsed if elapsed > 0 else 0.0

        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (15, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (40, 180, 80),
            2,
            cv2.LINE_AA
        )

        # 10. Send frame to interface
        self.frame_ready.emit(
            frame.copy()
        )

        if elapsed < 0.01:
            self.msleep(1)

    # =========================================
    # CLEANUP
    # =========================================

    def cleanup(self):

        if self.controller is not None:

            self.controller.status = "STOPPED"

        for module in reversed(self._started_modules):

            try:

                module.stop()

            except Exception as error:

                print(
                    f"[SHUTDOWN] Cleanup error: {error}"
                )

        self._started_modules.clear()

        print(
            "[SHUTDOWN] VisionSpeak worker stopped."
        )
