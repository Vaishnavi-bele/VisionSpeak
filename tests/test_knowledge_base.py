
from ai_intelligence.knowledge_base import KnowledgeBase

kb = KnowledgeBase()

test_objects = [
    "person",
    "bottle",
    "cup",
    "chair",
    "laptop",
    "cell phone",
    "dog"
]

for name in test_objects:

    result = kb.get_explanation(name)

    print(f"\nObject: {name}")
    print(f"Found: {result['found']}")
    print(f"Category: {result['category']}")
    print(f"Explanation: {result['description']}")
    print(f"Purpose: {result['purpose']}")

    assert result["found"], f"Missing knowledge for {name}"

print("\nAll knowledge base tests passed!")
