# app_streamlit.py
import streamlit as st
from utils.pdf_reader import read_text
from utils.text_cleaner import clean_text
from utils.summarizer import get_summarizer, summarize_long_text
from utils.formula_extractor import extract_formulas
from utils.definition_extractor import extract_definitions

st.title("Automatic Notes Summarizer")
uploaded = st.file_uploader("Upload PDF", type=["pdf"])
if uploaded:
    with open("tmp.pdf", "wb") as f:
        f.write(uploaded.getbuffer())
    text = read_text("tmp.pdf")
    clean = clean_text(text)
    st.header("Summary")
    summarizer = get_summarizer()
    bullets = summarize_long_text(clean, summarizer=summarizer)
    for b in bullets:
        st.write(b)
    st.header("Formulas")
    for f in extract_formulas(clean)[:30]:
        st.write(f)
    st.header("Definitions")
    for d in extract_definitions(clean)[:30]:
        st.write(d)
