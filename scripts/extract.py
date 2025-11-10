from pathlib import Path
import pdfplumber
import docx
import pandas as pd


def extract_text(file: Path) -> str:
    ext = file.suffix.lower()
    text = ""
    try:
        # TXT
        if ext == ".txt":
            text = file.read_text(encoding="utf-8")

        # PDF
        elif ext == ".pdf":
            with pdfplumber.open(file) as pdf:
                text = "\n".join([p.extract_text() or "" for p in pdf.pages])

        # DOCX
        elif ext == ".docx":
            doc = docx.Document(file)
            text = "\n".join([p.text for p in doc.paragraphs])

        # CSV
        elif ext == ".csv":
            df = pd.read_csv(file)
            text = df.to_string()

        # XLSX
        elif ext == ".xlsx":
            df = pd.read_excel(file)
            text = df.to_string()
        
        # MD (Markdown)
        elif ext == ".md":
            text = file.read_text(encoding="utf-8")

    except Exception as e:
        return f"ERROR_EXTRACTING_TEXT: {str(e)}"

    # Basic cleaning
    text = text.replace("\x00", "").strip()
    return text
