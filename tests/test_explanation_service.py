import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ai_intelligence.explaination_service import ExplanationService


def main():

    service = ExplanationService()

    # TEST 1: Known object
    print("\nTEST 1: Known object")

    result = service.explain("bottle")

    print(result["message"])

    assert result["success"] is True
    assert result["source"] == "local_knowledge"

    # TEST 2: Another known object
    print("\nTEST 2: Keyboard")

    result = service.explain("keyboard")

    print(result["message"])

    assert result["success"] is True

    # TEST 3: Unknown object without image
    print("\nTEST 3: Unknown object")

    result = service.explain("spaceship")

    print(result["message"])

    assert result["success"] is False
    assert result["requires_vision"] is True

    # TEST 4: Unknown object with image placeholder
    print("\nTEST 4: Vision fallback preparation")

    result = service.explain(
        "unknown_object",
        image=object()
    )

    print(result["message"])

    assert result["source"] == "vision_fallback_pending"

    print("\nAll Explanation Service Tests Passed!")


if __name__ == "__main__":
    main()
