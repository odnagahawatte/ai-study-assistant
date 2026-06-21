from sentence_transformers import SentenceTransformer
import chromadb
from ollama import chat

client = chromadb.PersistentClient(
    path="./db"
)

collection = client.get_collection(
    name="lecture_notes"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

topic = input("Topic: ")
difficulty = input(
    "Difficulty (easy/medium/hard): "
)

query_embedding = model.encode(topic)

results = collection.query(
    query_embeddings=[
        query_embedding.tolist()
    ],
    n_results=5
)

context = "\n\n".join(
    results["documents"][0]
)

prompt = f"""
Using ONLY the lecture notes below,
generate 10 UNIQUE multiple-choice questions.

Requirements:
- No duplicate questions.
- Cover different concepts.
- 4 options per question.
- Exactly one correct answer.
- Include answer key at the end.
- Use only information from the lecture notes.

Lecture Notes:

{context}
"""

response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response.message.content)