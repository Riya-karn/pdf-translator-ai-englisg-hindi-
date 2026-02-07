import streamlit as st
import time
from PyPDF2 import PdfReader
from deep_translator import GoogleTranslator
from deep_translator.exceptions import RequestError
from docx import Document

# ---------------- CONFIG ----------------
CHUNK_SIZE = 4000

st.set_page_config(page_title="PDF Translator AI", layout="centered")
st.title("Hii cutie!!🥰 I am a 📄 PDF Translator AI (English → Hindi)")

uploaded_file = st.file_uploader("mujhko istemal kro🌝", type=["pdf"])

lang_option = st.selectbox(
    "bolo kis language me bdl du🧐",
    ["Select language", "Hindi"]
)

generate = st.button("mera back pain ho rha dbao fir kaam krungi🙂")

# ---------------- FUNCTIONS ----------------
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text.strip()

def translate_chunks(text):
    translated = ""
    for i in range(0, len(text), CHUNK_SIZE):
        chunk = text[i:i+CHUNK_SIZE]

        for _ in range(3):  # retry
            try:
                result = GoogleTranslator(
                    source="auto",
                    target="hi"
                ).translate(chunk)

                translated += result + "\n"
                time.sleep(1.5)
                break
            except RequestError:
                time.sleep(3)
        else:
            translated += "[Translation skipped]\n"

    return translated

def create_docx(text, output_file):
    doc = Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)
    doc.save(output_file)

# ---------------- MAIN ----------------
if generate:
    if uploaded_file is None:
        st.error("Please upload a PDF")
    elif lang_option == "Select language":
        st.error("Please choose a language")
    else:
        with st.spinner("Translating..."):
            text = extract_text(uploaded_file)

            if not text:
                st.error("Could not extract text from PDF")
            else:
                hindi_text = translate_chunks(text)

                output_file = "translated_output.docx"
                create_docx(hindi_text, output_file)

                with open(output_file, "rb") as f:
                    st.success("Done! jao hindi me pdh lo english to ati nhi tmhe👀.")
                    st.download_button(
                        " Download Word File",
                        f,
                        file_name="translated_output.docx"
                    )


   