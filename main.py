# main.py
import argparse
from utils.pdf_reader import read_text
from utils.text_cleaner import clean_text
from utils.summarizer import summarize_long_text, get_summarizer
from utils.formula_extractor import extract_formulas
from utils.definition_extractor import extract_definitions

def process(path):
    raw = read_text(path)
    clean = clean_text(raw)
    summarizer = get_summarizer()
    bullets = summarize_long_text(clean, summarizer=summarizer)
    formulas = extract_formulas(clean)
    definitions = extract_definitions(clean)
    print("\n=== BULLET SUMMARY ===\n")
    for b in bullets:
        print(b)
    print("\n=== FORMULAS (sample) ===\n")
    for f in formulas[:20]:
        print("-", f)
    print("\n=== DEFINITIONS ===\n")
    for d in definitions[:20]:
        print("-", d)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="path to pdf")
    args = parser.parse_args()
    process(args.pdf)
