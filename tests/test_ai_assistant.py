
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ai_intelligence.ai_assistant import AIAssistant


def main():

    assistant = AIAssistant()

    assistant.start()

    # Simulated scene from Scene Interpreter
    scene = {
        "object_count": 3,

        "objects": [
            {
                "track_id": 1,
                "class_name": "person",
                "position": "middle-left"
            },
            {
                "track_id": 2,
                "class_name": "bottle",
                "position": "middle-right"
            },
            {
                "track_id": 3,
                "class_name": "chair",
                "position": "bottom-right"
            }
        ]
    }

    result = assistant.explain_scene(scene)

    print("\nVISION SPEAK RESPONSE")
    print("=" * 50)

    print(result["response"])

    print("\nDETAILED OBJECT INFORMATION")
    print("=" * 50)

    for item in result["explanations"]:

        print(f"\nObject: {item['name']}")
        print(f"Position: {item['position']}")
        print(f"Category: {item['category']}")
        print(f"Description: {item['description']}")
        print(f"Purpose: {item['purpose']}")
        print(f"Fun Fact: {item['fun_fact']}")

    assistant.stop()

    print("\nAll integration tests completed!")


if __name__ == "__main__":
    main()
