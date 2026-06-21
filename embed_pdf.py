from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# Read PDF
reader = PdfReader("CSC3141_L10_Fourier_Transform.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

# Split into chunks
chunk_size = 500

chunks = []

for i in range(0, len(text), chunk_size):
    chunks.append(text[i:i + chunk_size])

print(f"Chunks created: {len(chunks)}")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
embeddings = model.encode(chunks)

print("Embedding shape:")
print(embeddings.shape)

print("\nFirst chunk:")
print(chunks[0][:200])