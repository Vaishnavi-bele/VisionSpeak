from ai_intelligence.ai_assistant import AIAssistant

assistant = AIAssistant()

assistant.start()

questions = [
    "What is a dog?",
    "Tell me about a bicycle.",
    "What is a banana?",
    "What does a bird do?",
    "What is a butterfly?"
]

for question in questions:

    print("\nChild:", question)

    answer = assistant.answer_question(question)

    print("VisionSpeak:", answer)

assistant.stop()
