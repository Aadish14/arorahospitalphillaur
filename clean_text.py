import re

with open('pdf_content.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

cleaned_lines = []
current_para = []

for line in lines:
    line = line.strip()
    if not line:
        if current_para:
            cleaned_lines.append(" ".join(current_para))
            current_para = []
    else:
        current_para.append(line)

if current_para:
    cleaned_lines.append(" ".join(current_para))

with open('clean_pdf_content.txt', 'w', encoding='utf-8') as f:
    for c in cleaned_lines:
        f.write(c + "\n\n")

print("Cleaned text saved.")
