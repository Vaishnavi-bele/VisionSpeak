class ObjectEventManager:

    def __init__(self, memory_frames=30):

        self.memory_frames = memory_frames
        self.frame_count = 0
        self.active_objects = {}

    # -----------------------------------------
    # PROCESS CURRENT SCENE
    # -----------------------------------------

    def process(self, scene):

        self.frame_count += 1

        new_objects = []

        # Only process objects visible right now
        visible_objects = scene.get(
            "visible_objects",
            scene.get("objects", [])
        )

        current_ids = set()

        for obj in visible_objects:

            track_id = obj["track_id"]

            current_ids.add(track_id)

            if track_id in self.active_objects:

                self.active_objects[track_id] = (
                    self.frame_count
                )

            else:

                self.active_objects[track_id] = (
                    self.frame_count
                )

                new_objects.append(obj)

        # -------------------------------------
        # REMOVE EXPIRED OBJECTS
        # -------------------------------------

        expired_ids = []

        for track_id, last_seen in self.active_objects.items():

            frames_missing = (
                self.frame_count - last_seen
            )

            if frames_missing > self.memory_frames:

                expired_ids.append(track_id)

        for track_id in expired_ids:

            del self.active_objects[track_id]

        return new_objects

    # -----------------------------------------
    # RESET EVENT MEMORY
    # -----------------------------------------

    def reset(self):

        self.frame_count = 0
        self.active_objects.clear()
