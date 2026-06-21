from sentence_transformers import SentenceTransformer
import chromadb

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection(
    name="lecture_notes"
)

model = SentenceTransformer("all-MiniLM-L6-v2")

question = input("Question: ")

query_embedding = model.encode(question)

results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=2
)

print("\nMost relevant chunks:\n")

for doc, meta in zip(
    results["documents"][0],
    results["metadatas"][0]
):

    print(f"\nSource: {meta['source']}")
    print("-" * 50)
    print(doc)