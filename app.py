from ollama import chat

print("AI Study Assistant")
print("Type 'quit' to exit.\n")

messages = [
    {
        "role": "system",
        "content": (
            "You are an expert computer science tutor. "
            "Explain concepts clearly with examples."
        )
    }
]

while True:
    question = input("You: ")

    if question.lower() == "quit":
        break

    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    response = chat(
        model="llama3.2",
        messages=messages
    )

    answer = response.message.content

    print("\nAI:", answer)
    print()

    messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )