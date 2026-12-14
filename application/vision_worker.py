import time
import cv2

from PySide6.QtCore import QThread, Signal

class VisionWorker(QThread):
    frame_ready = Signal(object)
    object_detected = Signal(str, str, str, str)
    speech_requested = Signal(str)
    error_occurred = Signal(str)

    def __init__(self, controller, parent=None):
        super().__init__(parent)

        self.controller = controller
        self._running = False

    def run(self):
        self._running = True
        started_modules = []

        try:
            # Start only the camera and AI.
            # The unfinished Quiz module is intentionally excluded.
            modules = [
                self.controller.camera,
                self.controller.ai,
            ]

            for module in modules:
                module.start()
                started_modules.append(module)

            self.controller.status = "RUNNING"

            while self._running and not self.isInterruptionRequested():

                frame_start = time.perf_counter()

                # 1. Read camera frame
                frame = self.controller.camera.read_frame()

                if frame is None:
                    self.msleep(10)
                    continue

                # 2. Detect objects
                detections = self.controller.detector.detect(frame)

                # 3. Track detected objects
                tracks = self.controller.tracker.update(detections)

                # 4. Interpret the scene
                scene = self.controller.scene_interpreter.interpret(
                    tracks,
                    frame.shape
                )

                # 5. Get descriptions for currently visible objects
                description_map = {}

                visible_objects = scene.get(
                    "visible_objects",
                    scene.get("objects", [])
                )

                for obj in visible_objects:

                    track_id = obj["track_id"]
                    name = obj["class_name"]

                    information = self.controller.ai.explain_object(name)

                    short_description = information.get(
                        "short_description",
                        f"I can see a {name}."
                    )

                    description_map[track_id] = {
                        "name": name,
                        "category": information.get("category", "Unknown"),
                        "short_description": short_description,
                    }

                # 6. Process newly discovered objects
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

                    # Send complete explanation to the UI
                    self.object_detected.emit(
                        name,
                        category,
                        short_description,
                        full_description
                    )

                    # Speak only when a new object is discovered
                    self.speech_requested.emit(item["response"])

                # 7. Draw bounding boxes and descriptions
                frame_height, frame_width = frame.shape[:2]

                for track in tracks:

                    x1, y1, x2, y2 = map(
                        int,
                        track.box
                    )

                    track_id = track.track_id
                    name = track.class_name

                    details = description_map.get(track_id, {})

                    short_description = details.get(
                        "short_description",
                        f"I can see a {name}."
                    )

                    # Keep the overlay readable.
                    # The complete explanation remains in the UI panel.
                    short_label = short_description.replace(
                        "\n",
                        " "
                    )

                    if len(short_label) > 55:
                        short_label = short_label[:52] + "..."

                    # Keep coordinates inside the frame
                    x1 = max(0, min(x1, frame_width - 1))
                    y1 = max(0, min(y1, frame_height - 1))
                    x2 = max(0, min(x2, frame_width - 1))
                    y2 = max(0, min(y2, frame_height - 1))

                    # Bounding box
                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (40, 180, 80),
                        2
                    )

                    # Object name and tracking ID
                    object_label = f"{name} #{track_id}"

                    cv2.putText(
                        frame,
                        object_label,
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        (40, 180, 80),
                        2,
                        cv2.LINE_AA
                    )

                    # Short object description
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

                # 8. Display detection count
                object_count = len(visible_objects)

                cv2.putText(
                    frame,
                    f"Objects discovered: {object_count}",
                    (15, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.65,
                    (40, 180, 80),
                    2,
                    cv2.LINE_AA
                )

                # 9. Send frame to the interface
                self.frame_ready.emit(frame.copy())

                # Small delay to avoid unnecessary CPU usage
                elapsed = time.perf_counter() - frame_start

                if elapsed < 0.01:
                    self.msleep(1)

        except Exception as error:
            self.error_occurred.emit(str(error))

        finally:
            self.controller.status = "STOPPED"

            # Stop modules in reverse order
            for module in reversed(started_modules):

                try:
                    module.stop()

                except Exception as error:
                    print(
                        f"[VISION WORKER] Module shutdown error: {error}"
                    )

            self._running = False

    def stop(self):
        self._running = False
        self.requestInterruption()
