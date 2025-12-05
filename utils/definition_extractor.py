import re

KEYWORDS = ["defined as", "is defined as", "refers to", "is called", "is a", "is an", "means", "denotes", "is defined"]

def extract_definitions(text, max_results=50):
    lines = re.split(r'[\n\.]\s*', text)
    defs = []
    for line in lines:
        low = line.lower()
        if any(k in low for k in KEYWORDS):
            if 5 <= len(line.split()) <= 60:
                defs.append(line.strip())
        elif ':' in line and len(line.split()) <= 40:
            lhs, rhs = line.split(':', 1)
            if 1 <= len(lhs.split()) <= 6:
                defs.append(f"{lhs.strip()}: {rhs.strip()}")
        if len(defs) >= max_results:
            break
    seen = set()
    uniq = []
    for d in defs:
        if d not in seen:
            uniq.append(d)
            seen.add(d)
    return uniq
