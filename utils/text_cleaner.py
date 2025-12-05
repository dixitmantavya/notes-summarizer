# utils/text_cleaner.py
import re

def clean_text(text):
    # normalize newlines
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    # remove repeated newlines
    text = re.sub(r'\n{2,}', '\n\n', text)
    # remove simple page headers/footers like "Page 1" or lines with many dashes
    text = re.sub(r'Page\s*\d+', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\n[-\s]{3,}\n', '\n', text)
    # strip extra spaces
    text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    return text
