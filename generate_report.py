import os
import sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# Paths
plain_path = r"C:/Users/hp/.gemini/antigravity/brain/cfb1fa2a-be21-44ea-891f-a40f8d428b1f/report_plain.txt"
output_path = r"c:/Users/hp/OneDrive/Desktop/GBM_Project/Capstone_Report_GBM.docx"

if not os.path.exists(plain_path):
    print(f"Plain text file not found: {plain_path}")
    sys.exit(1)

# Read the plain text
with open(plain_path, "r", encoding="utf-8", errors="ignore") as f:
    lines = [line.rstrip() for line in f.readlines()]

# Create a new Word document
doc = Document()
# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# Helper to add headings based on simple markers (assuming original doc used uppercase headings)
for line in lines:
    if not line.strip():
        continue
    # Simple heuristic: if line is all caps and short, treat as heading 1
    stripped = line.strip()
    if stripped.isupper() and len(stripped.split()) <= 6:
        doc.add_heading(stripped, level=1)
    elif stripped.startswith('Chapter'):
        doc.add_heading(stripped, level=1)
    elif stripped.startswith('1.') or stripped.startswith('2.') or stripped.startswith('3.'):
        # assume numeric headings
        level = stripped.count('.')
        if level == 1:
            doc.add_heading(stripped, level=1)
        elif level == 2:
            doc.add_heading(stripped, level=2)
        else:
            doc.add_heading(stripped, level=3)
    else:
        p = doc.add_paragraph(stripped)
        p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

# Save the document
doc.save(output_path)
print(f"Report generated at {output_path}")
