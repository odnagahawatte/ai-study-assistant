from pypdf import PdfReader

reader = PdfReader("CSC3141_L10_Fourier_Transform.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

chunk_size = 500

chunks = []

for i in range(0, len(text), chunk_size):
    chunks.append(text[i:i + chunk_size])

print(f"Total chunks: {len(chunks)}")

print("\nFirst chunk:\n")
print(chunks[0])