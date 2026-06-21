from pypdf import PdfReader

reader = PdfReader("CSC3141_L10_Fourier_Transform.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

print(text[:3000])