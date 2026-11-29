# Converts the LinkedIn profile PDF (LinkedIn: Resources -> Save to PDF) into me/linkedin.txt
# Same PdfReader code as in week 1, lab 3 of the course.
from pypdf import PdfReader

PDF_FILE = "me/linkedin.pdf"
TXT_FILE = "me/linkedin.txt"

reader = PdfReader(PDF_FILE)

linkedin = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text

with open(TXT_FILE, "w", encoding="utf-8") as f:
    f.write(linkedin)

print(f"Saved {len(reader.pages)} pages from {PDF_FILE} to {TXT_FILE}")
