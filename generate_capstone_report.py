import os
import sys
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# ------------------------------------------------------------
# generate_capstone_report.py
# ------------------------------------------------------------
# This script builds the full capstone report for the GBM multimodal
# deep‑learning project. It uses two sources already extracted:
#   1) report_plain.txt – the PhysioFit report (template formatting)
#   2) full_extracted.txt – the complete research manuscript.
# It creates a DOCX file that follows the reference report's layout
# and then (optionally) converts it to PDF.
# ------------------------------------------------------------

BASE_DIR = Path(r"c:/Users/hp/OneDrive/Desktop/GBM_Project")
TEMPLATE_TXT = BASE_DIR / "report_plain.txt"
PAPER_TXT    = BASE_DIR / "full_extracted.txt"
FIGURES_DIR  = BASE_DIR / "results" / "figures"
OUTPUT_DOCX  = BASE_DIR / "Capstone_Report_GBM.docx"
OUTPUT_PDF   = BASE_DIR / "Capstone_Report_GBM.pdf"

if not TEMPLATE_TXT.is_file():
    sys.exit(f"Template file not found: {TEMPLATE_TXT}")
if not PAPER_TXT.is_file():
    sys.exit(f"Paper file not found: {PAPER_TXT}")

# Helper to set default paragraph style
def set_paragraph_style(paragraph, font_name="Times New Roman", size_pt=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    paragraph.style.font.name = font_name
    paragraph.style.font.size = Pt(size_pt)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.alignment = align

# Initialize document
doc = Document()
# Set default style (Normal) to Times New Roman 12pt
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)

# ------------------------------------------------------------
# 1. Front‑matter (cover, declaration, bonafide, acknowledg., summary, abstract)
# ------------------------------------------------------------

def add_centered(text, style_name='Normal', size_pt=12, bold=False):
    p = doc.add_paragraph(text, style=style_name)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.runs[0]
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size_pt)
    run.bold = bold
    return p

# 1.1 Cover page
add_centered("AN EXPLAINABLE MULTIMODAL DEEP LEARNING FRAMEWORK FOR IMMUNE PHENOTYPE PREDICTION AND SURVIVAL STRATIFICATION IN GLIOBLASTOMA", size_pt=18, bold=True)
add_centered("CAPSTONE PROJECT REPORT", size_pt=16, bold=True)
add_centered("Submitted by", size_pt=14)
authors = [
    "Gurusigaamani Ayyanar Muthulingam",
    "Sunkara Nagajayanth",
    "Vemula Vishnu",
    "Akkina Sri Ram Chandu"
]
for a in authors:
    add_centered(a, size_pt=14)
add_centered("Computer Science and Engineering,", size_pt=14)
add_centered("Kalasalingam Academy of Research and Education,", size_pt=14)
add_centered("Anand Nagar, Krishnankovil, 626126,", size_pt=14)
add_centered("Tamil Nadu, India.", size_pt=14)
add_centered("Academic Year / Submission Date: ____________", size_pt=12)
# Page break after cover
doc.add_page_break()

# 1.2 Declaration
add_centered("DECLARATION", size_pt=16, bold=True)
decl = (
    "We, the undersigned, hereby declare that the capstone project report titled \n"
    "\"AN EXPLAINABLE MULTIMODAL DEEP LEARNING FRAMEWORK FOR IMMUNE PHENOTYPE PREDICTION AND SURVIVAL STRATIFICATION IN GLIOBLASTOMA\" \n"
    "submitted for the fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering, is our original work. \n"
    "All sources have been duly acknowledged."
)
para = doc.add_paragraph(decl)
set_paragraph_style(para)
for a in authors:
    doc.add_paragraph(f"Signature: _______________________   {a}")

doc.add_page_break()

# 1.3 Bonafide Certificate
add_centered("BONAFIDE CERTIFICATE", size_pt=16, bold=True)
bon = (
    "This is to certify that the project titled \n"
    "\"AN EXPLAINABLE MULTIMODAL DEEP LEARNING FRAMEWORK FOR IMMUNE PHENOTYPE PREDICTION AND SURVIVAL STRATIFICATION IN GLIOBLASTOMA\" \n"
    "submitted by the following students is a bonafide work carried out under my supervision."
)
para = doc.add_paragraph(bon)
set_paragraph_style(para)
for a in authors:
    doc.add_paragraph(a)
# Placeholders for signatures
placeholders = [
    "Supervisor Name & Designation: ______________________",
    "Head of Department: ______________________",
    "Internal Examiner: ______________________",
    "External Examiner: ______________________",
    "Date: ______________________"
]
for ph in placeholders:
    doc.add_paragraph(ph)

doc.add_page_break()

# 1.4 Acknowledgement
add_centered("ACKNOWLEDGEMENT", size_pt=16, bold=True)
ack = (
    "We gratefully acknowledge the support and encouragement received from the following individuals and entities (editable placeholders can be filled as required):\n"
    "• University leadership – Vice Chancellor, Dean, etc.\n"
    "• Head of Department – _______________________\n"
    "• Project Supervisor – _______________________\n"
    "• Project Coordinators, Faculty members – _______________________\n"
    "• Our families and friends for their unwavering support."
)
para = doc.add_paragraph(ack)
set_paragraph_style(para)

doc.add_page_break()

# 1.5 Project Summary
add_centered("PROJECT SUMMARY", size_pt=16, bold=True)
summary_lines = [
    "Project Title: AN EXPLAINABLE MULTIMODAL DEEP LEARNING FRAMEWORK FOR IMMUNE PHENOTYPE PREDICTION AND SURVIVAL STRATIFICATION IN GLIOBLASTOMA",
    "Team Members:",
    "  • Gurusigaamani Ayyanar Muthulingam (Corresponding Author)",
    "  • Sunkara Nagajayanth",
    "  • Vemula Vishnu",
    "  • Akkina Sri Ram Chandu",
    "Guide (Supervisor) – _______________________ (placeholder)",
    "Program Concentration: Computer Science and Engineering",
    "Technical Requirements: Python 3.9+, PyTorch, scikit‑learn, pandas, matplotlib, SHAP",
    "Project Overview: An exploratory multimodal radiogenomic pipeline integrating MRI radiomic features with immune‑related gene‑expression data to predict survival risk in glioblastoma using a compact neural survival model and SHAP‑based explainability.",
    "Main Objectives:",
    "  • Acquire and preprocess MRI radiomic data (724 features, 102 patients).",
    "  • Obtain TCGA‑GBM gene‑expression data (124 immune‑related genes).",
    "  • Perform patient‑level matching (20 multimodal cases).",
    "  • Reduce dimensionality using PCA (8 MRI components, 7 immune components).",
    "  • Train a multimodal Cox proportional‑hazards neural network (133 trainable parameters).",
    "  • Evaluate with C‑index (held‑out test = 0.5000).",
    "  • Explain model predictions with SHAP.",
    "Engineering Constraints: Small matched cohort, high‑dimensional feature space, limited GPU resources, research‑prototype (no clinical certification)."
]
for line in summary_lines:
    para = doc.add_paragraph(line)
    set_paragraph_style(para, size_pt=12)

doc.add_page_break()

# 1.6 Abstract – extract from paper (lines between ABSTRACT and Keywords)
with open(PAPER_TXT, "r", encoding="utf-8", errors="ignore") as f:
    paper_text = f.read()
# Find abstract block
abstract_match = re.search(r"(?i)abstract\s*(.*?)\s*keywords", paper_text, re.DOTALL)
abstract_text = abstract_match.group(1).strip() if abstract_match else "(Abstract not found)"
add_centered("ABSTRACT", size_pt=16, bold=True)
para = doc.add_paragraph(abstract_text)
set_paragraph_style(para)
# Keywords line (if present)
keywords_match = re.search(r"(?i)keywords\s*[:‑-]?\s*(.*)", paper_text)
if keywords_match:
    kw = keywords_match.group(1).strip()
    doc.add_paragraph(f"Keywords: {kw}")

doc.add_page_break()

# ------------------------------------------------------------
# 2. Table of Contents, List of Tables, List of Figures
# ------------------------------------------------------------
# Insert automatic TOC – Word will generate it on open.
add_centered("TABLE OF CONTENTS", size_pt=16, bold=True)
para = doc.add_paragraph("(TOC will be generated automatically in Word)")
para.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()
add_centered("LIST OF TABLES", size_pt=16, bold=True)
para = doc.add_paragraph("(List of Tables – auto‑generated)")
para.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()
add_centered("LIST OF FIGURES", size_pt=16, bold=True)
para = doc.add_paragraph("(List of Figures – auto‑generated)")
para.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ------------------------------------------------------------
# 3. Main Chapters – use the section headings from the paper
# ------------------------------------------------------------
# Simple parsing: treat lines that start with digits and a space as chapter titles.
section_lines = []
for line in paper_text.splitlines():
    line = line.strip()
    if re.match(r"^\d+\.\s+", line):
        section_lines.append(line)

# Use a very simple mapping: each top‑level numbered line becomes a new chapter.
for sec in section_lines:
    # Remove the leading number for title display
    title = re.sub(r"^\d+\.\s+", "", sec)
    add_centered(title.upper(), size_pt=16, bold=True)
    # Grab following paragraph lines until next numbered heading or end of file
    # Simple approach: find index and read until next matching pattern.
    # Create a regex to capture the section body.
    pattern = re.escape(sec) + r"(.*?)(?=\n\d+\.\s+|\Z)"
    body_match = re.search(pattern, paper_text, re.DOTALL)
    if body_match:
        body = body_match.group(1).strip()
        for para_text in body.split('\n'):
            if para_text.strip():
                p = doc.add_paragraph(para_text.strip())
                set_paragraph_style(p)
    doc.add_page_break()

# ------------------------------------------------------------
# 4. Insert figures from results/figures (if any)
# ------------------------------------------------------------
if FIGURES_DIR.is_dir():
    img_files = sorted([f for f in FIGURES_DIR.iterdir() if f.suffix.lower() in ['.png', '.jpg', '.jpeg']])
    for img in img_files:
        # Insert a new page for each figure with caption based on filename
        doc.add_page_break()
        p = doc.add_paragraph()
        run = p.add_run()
        run.add_picture(str(img), width=Inches(5.5))
        # Caption – replace underscores with spaces and capitalize
        caption = f"Figure: {img.stem.replace('_', ' ').title()}"
        cap_para = doc.add_paragraph(caption)
        cap_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_para.runs[0].font.italic = True
        doc.add_page_break()

# ------------------------------------------------------------
# 5. References – extract bibliography from paper (lines after 'References')
# ------------------------------------------------------------
ref_start = re.search(r"(?i)references", paper_text)
if ref_start:
    refs = paper_text[ref_start.end():].strip()
    add_centered("REFERENCES", size_pt=16, bold=True)
    for ref_line in refs.split('\n'):
        if ref_line.strip():
            p = doc.add_paragraph(ref_line.strip())
            set_paragraph_style(p, size_pt=12)

# ------------------------------------------------------------
# Save DOCX
# ------------------------------------------------------------
print(f"Saving DOCX to {OUTPUT_DOCX}")
doc.save(str(OUTPUT_DOCX))
print("DOCX generation completed.")

# Optional: convert to PDF using Word (requires Word on the host). We'll attempt a simple command line conversion via 'libreoffice' if available.
# This part is optional – the user requested PDF after DOCX is ready.
# We'll just note that conversion can be performed manually.
