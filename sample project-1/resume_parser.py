import pdfplumber
from docx import Document

def extract_text_from_pdf(file):
    """Extracts text from a PDF file object."""
    with pdfplumber.open(file) as pdf:
        text = ""
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    return text

def extract_text_from_docx(file):
    """Extracts text from a DOCX file object."""
    doc = Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

def parse_resume(uploaded_file):
    """Handles different file formats and returns extracted text."""
    if uploaded_file.name.endswith('.pdf'):
        return extract_text_from_pdf(uploaded_file)
    elif uploaded_file.name.endswith('.docx'):
        return extract_text_from_docx(uploaded_file)
    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
