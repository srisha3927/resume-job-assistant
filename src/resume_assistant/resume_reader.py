
from pathlib import Path
from pypdf import PdfReader


def extract_resume_text(pdf_path: str) -> str:
    """Extract text from a PDF resume."""

    file_path = Path(pdf_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Resume PDF not found: {file_path}")

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    reader = PdfReader(str(file_path))
    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            extracted_pages.append(text.strip())
        else:
            print(f"Warning: No text extracted from page {page_number}.")

    return "\n\n".join(extracted_pages)


