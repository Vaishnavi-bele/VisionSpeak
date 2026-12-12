
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ai_intelligence.ai_assistant import AIAssistant


def main():

    assistant = AIAssistant()
    assistant.start()

    scene = {
        "object_count": 1,
        "objects": [
            {
                "track_id": 1,
                "class_name": "bottle",
                "position": "middle-left"
            }
        ]
    }

    print("\nFIRST FRAME")

    results = assistant.explain_new_objects(scene)

    for result in results:
        print(result["response"])

    print("\nSECOND FRAME")

    results = assistant.explain_new_objects(scene)

    print("New explanations:", len(results))

    assert len(results) == 0

    print("\nTHIRD FRAME: NEW OBJECT")

    scene["objects"].append({
        "track_id": 2,
        "class_name": "chair",
        "position": "bottom-right"
    })

    scene["object_count"] = 2

    results = assistant.explain_new_objects(scene)

    for result in results:
        print(result["response"])

    assert len(results) == 1
    assert results[0]["class_name"] == "chair"

    assistant.stop()

    print("\nAll live intelligence tests passed!")


if __name__ == "__main__":
    main()
