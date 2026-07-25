import os

from PyPDF2 import PdfReader
from docx import Document


def extract_text(file_path: str) -> str:
    """
    Extract text from PDF or DOCX files.
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    else:
        raise ValueError(
            "Unsupported file format. Please upload a PDF or DOCX file."
        )


def extract_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF.
    """

    text_parts = []

    reader = PdfReader(file_path)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text_parts.append(page_text)

    return "\n".join(text_parts).strip()


def extract_docx(file_path: str) -> str:
    """
    Extract text from DOCX paragraphs and tables.
    """

    document = Document(file_path)

    text_parts = []

    # ---------------------------------------------
    # Extract normal paragraphs
    # ---------------------------------------------

    for paragraph in document.paragraphs:

        text = paragraph.text.strip()

        if text:
            text_parts.append(text)

    # ---------------------------------------------
    # Extract text from tables
    # ---------------------------------------------

    for table in document.tables:

        for row in table.rows:

            for cell in row.cells:

                cell_text = cell.text.strip()

                if cell_text:
                    text_parts.append(cell_text)

    return "\n".join(text_parts).strip()