"""Extract plain text from an uploaded PDF file."""

import io
import PyPDF2


def extract_text_from_pdf(uploaded_file) -> str:
    """Return all text from a Streamlit UploadedFile (PDF)."""
    reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()
