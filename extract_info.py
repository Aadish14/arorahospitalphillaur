import re

with open('pdf_content.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

text = " ".join([line.strip() for line in lines if line.strip()])

keywords = ["Mission", "Vision", "Department", "Service", "Doctor ", "Contact", "Address", "Emergency", "Timing", "Achievement", "Infrastructure", "Statistic"]

with open('extracted_info.txt', 'w', encoding='utf-8') as out:
    for kw in keywords:
        out.write(f"\n--- {kw.upper()} ---\n")
        matches = re.finditer(r'.{0,150}' + re.escape(kw) + r'.{0,300}', text, re.IGNORECASE)
        for i, m in enumerate(matches):
            if i > 15: break
            out.write("..." + m.group(0) + "...\n")
