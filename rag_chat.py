from sentence_transformers import SentenceTransformer
import chromadb
from ollama import chat

# Load database
client = chromadb.PersistentClient(path="./db")

collection = client.get_collection(
    name="lecture_notes"
)

# Load embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("AI Study Assistant")
print("Type 'quit' to exit.\n")

while True:

    question = input("You: ")

    if question.lower() == "quit":
        break

    # Convert question to embedding
    query_embedding = model.encode(question)

    # Search database
    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=3
    )
    sources = []
    for meta in results["metadatas"][0]:
        sources.append(meta["source"])
    sources = list(set(sources))


    context = "\n\n".join(
        results["documents"][0]
    )

    prompt = f"""
Use ONLY the lecture notes below to answer.

Lecture Notes:
{context}

Question:
{question}
"""

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": "You are an academic tutor."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nAI:")
    print(response.message.content)
    print()
    print("\nSources:")

    for source in sources:
        print("-", source)