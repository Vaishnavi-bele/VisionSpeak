

from ai_intelligence.event_manager import ObjectEventManager


manager = ObjectEventManager(memory_frames=3)

scene_1 = {
    "objects": [],
    "visible_objects": [
        {
            "track_id": 1,
            "class_name": "bottle",
            "position": "middle-left"
        }
    ]
}

scene_2 = {
    "objects": [],
    "visible_objects": [
        {
            "track_id": 1,
            "class_name": "bottle",
            "position": "middle-left"
        }
    ]
}

scene_3 = {
    "objects": [],
    "visible_objects": [
        {
            "track_id": 2,
            "class_name": "person",
            "position": "middle-center"
        }
    ]
}

# First object should be new
result_1 = manager.process(scene_1)
assert len(result_1) == 1

# Same tracking ID should not be announced again
result_2 = manager.process(scene_2)
assert len(result_2) == 0

# New tracking ID should be announced
result_3 = manager.process(scene_3)
assert len(result_3) == 1

assert result_3[0]["class_name"] == "person"

print("Test 1 passed: New object detection")
print("Test 2 passed: Duplicate announcement prevention")
print("Test 3 passed: New tracking ID detection")
print("\nAll event manager tests passed!")
