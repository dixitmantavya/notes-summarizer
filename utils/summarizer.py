from transformers import pipeline
import math

SUMMARIZER_MODEL = "sshleifer/distilbart-cnn-12-6"

def _chunk_text(text, max_tokens=800):
    chunks = []
    chunk_size = max_tokens * 4 
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks

def get_summarizer():
    return pipeline("summarization", model=SUMMARIZER_MODEL)

def summarize_long_text(text, summarizer=None, bullets=True):
    if summarizer is None:
        summarizer = get_summarizer()

    chunks = _chunk_text(text)
    summaries = []

    for c in chunks:
        c = c.strip()  # remove leading/trailing spaces

        # skip very short or empty chunks
        if len(c) < 10:
            continue

        try:
            # keep str() and type: ignore
            out = str(summarizer(c, max_length=150, min_length=40, do_sample=False)[0]["summary_text"])  # type: ignore
            summaries.append(out.strip())
        except Exception as e:
            print("Skipped a chunk due to summarizer error:", e)
            continue

    if not summaries:
        return ["(No summary could be generated)"]  # safe fallback

    combined = " ".join(summaries)

    try:
        final = str(summarizer(combined, max_length=180, min_length=50, do_sample=False)[0]["summary_text"])  # type: ignore
    except Exception as e:
        print("Second-pass summary failed:", e)
        final = combined[:500]  # fallback to combined text

    final = final.strip()

    if bullets:
        sents = [s.strip().rstrip('.') for s in final.replace(" .", ".").split(". ") if s.strip()]
        return ["• " + s for s in sents]

    return [final]
