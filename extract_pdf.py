import sys

try:
    import pypdf
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf"])
    import pypdf

reader = pypdf.PdfReader('Nursing Home Website Information Gathering.pdf')
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

with open('pdf_content.txt', 'w', encoding='utf-8') as f:
    f.write(text)

print("Extraction complete.")
