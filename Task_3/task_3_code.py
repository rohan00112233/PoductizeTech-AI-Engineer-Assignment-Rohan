import streamlit as st
import google.generativeai as genai
import docx
from docx import Document
import fitz
import io

def extract_text_from_pdf(file):
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    return text

def extract_text_from_docx(uploaded_docx):
    doc = Document(uploaded_docx)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return "\n".join(full_text)

def fill_template_with_gemini(api_key, template_text, reports_text):
    genai.configure(api_key=api_key)
    prompt = f"""
TEMPLATE:
{template_text}

PHOTO REPORT TEXT:
{reports_text}

Generate the filled template:
"""
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)
    return response.text

def save_filled_docx(template_doc, filled_text):
    new_doc = Document()
    for line in filled_text.split("\n"):
        new_doc.add_paragraph(line)
    output = io.BytesIO()
    new_doc.save(output)
    output.seek(0)
    return output

st.set_page_config(page_title="GLR Automation", layout="wide")

st.title("GLR Automation")

api_key = st.text_input("API Key", type="password")
template_file = st.file_uploader("Upload Template (.docx)", type=["docx"])
pdf_files = st.file_uploader("Upload Reports (.pdf)", type=["pdf"], accept_multiple_files=True)

if st.button("Generate"):
    if not api_key:
        st.stop()
    if not template_file:
        st.stop()
    if not pdf_files:
        st.stop()

    template_text = extract_text_from_docx(template_file)

    all_reports_text = ""
    for file in pdf_files:
        all_reports_text += extract_text_from_pdf(file)

    try:
        filled_output = fill_template_with_gemini(api_key, template_text, all_reports_text)
    except:
        st.stop()

    st.text_area("", filled_output, height=300)

    final_docx = save_filled_docx(template_file, filled_output)

    st.download_button(
        label="Download DOCX",
        data=final_docx,
        file_name="Filled_GLR_Report.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
