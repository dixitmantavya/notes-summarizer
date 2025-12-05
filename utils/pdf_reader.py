import pdfplumber as pd
from PyPDF2 import PdfReader

def read_text(path):
    text = []
    try:
        with pd.open(path) as pdf:
            for page in pdf.pages:
                page_text=page.extract_text()
                if page_text:
                    text.append(page_text)
    except:
        reader = PdfReader(path)
        for p in reader.pages:
            try:
                page_text = p.extract_text()
            except Exception:
                page_text = ""
            if page_text:
                text.append(page_text)
    return "\n".join(text)
