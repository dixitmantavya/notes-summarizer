import re

FORMULA_REGEX = re.compile(r'([A-Za-z0-9α-ωΑ-Ω\+\-\*/=\^_{}\(\)\[\]\s]{3,})')

def extract_formulas(text, max_results=50):
    candidates = FORMULA_REGEX.findall(text)
    formulas = []
    for cand in candidates:
        cand = cand.strip()
        if any(s in cand for s in ['=', '+', '-', '^', '/', '*']) and 3 <= len(cand) <= 200:
            if len(re.sub(r'[^A-Za-z]', '', cand)) / max(1, len(cand)) < 0.6:
                formulas.append(cand)
        if len(formulas) >= max_results:
            break
        
    seen = set()
    uniq = []
    for f in formulas:
        if f not in seen:
            uniq.append(f)
            seen.add(f)
    return uniq
