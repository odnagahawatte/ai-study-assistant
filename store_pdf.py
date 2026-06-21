from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
import re

# Embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# ChromaDB
client = chromadb.PersistentClient(
    path="./db"
)

# Delete old collection
try:
    client.delete_collection("lecture_notes")
except:
    pass

collection = client.create_collection(
    "lecture_notes"
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

pdf_folder = "pdfs"

chunk_count = 0

for pdf_file in os.listdir(pdf_folder):

    if not pdf_file.endswith(".pdf"):
        continue

    pdf_path = os.path.join(
        pdf_folder,
        pdf_file
    )

    print(f"Processing: {pdf_file}")

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:

            page_text = re.sub(
                r"\s+",
                " ",
                page_text
            )

            text += page_text + "\n"

    chunks = splitter.split_text(text)

    embeddings = model.encode(chunks)

    for i, chunk in enumerate(chunks):

        collection.add(
            ids=[f"{pdf_file}_{i}"],
            documents=[chunk],
            embeddings=[embeddings[i].tolist()],
            metadatas=[
                {
                    "source": pdf_file
                }
            ]
        )

        chunk_count += 1

print(f"\nStored {chunk_count} chunks successfully!")