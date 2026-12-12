import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from vision_system.scene_interpreter import SceneInterpreter

class FakeTrack:

    def __init__(self, track_id, class_name, box):
        self.track_id = track_id
        self.class_name = class_name
        self.box = box


def run_test(name, tracks):

    print(f"\n{'=' * 45}")
    print(name)
    print("=" * 45)

    interpreter = SceneInterpreter()

    scene = interpreter.interpret(
        tracks,
        (480, 640, 3)
    )

    print("\nDescription:")
    print(scene["description"])

    print("\nObject counts:")
    print(scene["class_counts"])

    print("\nRelationships:")
    for relation in scene["relationships"]:
        print(relation)

    assert scene["object_count"] == len(tracks)

    print("\nTest passed!")


# TEST 1: Multiple different objects

run_test(
    "TEST 1 - Multiple Objects",
    [
        FakeTrack(1, "person", [50, 100, 250, 450]),
        FakeTrack(2, "bottle", [400, 200, 470, 350]),
        FakeTrack(3, "chair", [550, 150, 750, 400])
    ]
)


# TEST 2: Repeated objects

run_test(
    "TEST 2 - Repeated Objects",
    [
        FakeTrack(1, "bottle", [50, 100, 120, 250]),
        FakeTrack(2, "bottle", [200, 100, 270, 250]),
        FakeTrack(3, "person", [400, 100, 550, 450])
    ]
)


# TEST 3: Empty scene

run_test(
    "TEST 3 - Empty Scene",
    []
)
