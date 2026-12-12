
from vision_system.scene_interpreter import SceneInterpreter


class FakeTrack:

    def __init__(self, track_id, class_name, box):

        self.track_id = track_id
        self.class_name = class_name
        self.box = box


def run_tests():

    interpreter = SceneInterpreter(
        memory_frames=2
    )

    frame_shape = (480, 640, 3)

    bottle = FakeTrack(
        1,
        "bottle",
        (100, 100, 180, 250)
    )

    person = FakeTrack(
        2,
        "person",
        (350, 80, 500, 400)
    )

    # Test 1: Initial detection
    scene = interpreter.interpret(
        [bottle, person],
        frame_shape
    )

    assert scene["object_count"] == 2

    print("Test 1 passed: Initial detection")

    # Test 2: One object temporarily disappears
    scene = interpreter.interpret(
        [person],
        frame_shape
    )

    assert scene["object_count"] == 2

    print("Test 2 passed: Temporary detection gap")

    # Test 3: Object returns with same tracking ID
    scene = interpreter.interpret(
        [bottle, person],
        frame_shape
    )

    assert scene["object_count"] == 2

    print("Test 3 passed: Object memory")

    # Test 4: Object permanently disappears
    scene = interpreter.interpret(
        [person],
        frame_shape
    )

    scene = interpreter.interpret(
        [person],
        frame_shape
    )

    scene = interpreter.interpret(
        [person],
        frame_shape
    )

    assert scene["object_count"] == 1

    print("Test 4 passed: Expired object removal")

    # Test 5: Class counting
    scene = interpreter.interpret(
        [
            FakeTrack(2, "person", (350, 80, 500, 400)),
            FakeTrack(3, "bottle", (200, 100, 250, 250)),
            FakeTrack(4, "bottle", (260, 100, 310, 250))
        ],
        frame_shape
    )

    assert scene["class_counts"]["bottle"] == 2

    print("Test 5 passed: Class counting")

    print("\nAll scene stability tests passed!")


if __name__ == "__main__":

    run_tests()
