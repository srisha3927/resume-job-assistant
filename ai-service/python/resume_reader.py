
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


if __name__ == "__main__":
    pdf_path = input("Enter the path to your resume PDF: ").strip().strip('"')

    try:
        resume_text = extract_resume_text(pdf_path)

        if resume_text:
            print("\n--- Extracted Resume Text ---\n")
            print(resume_text)
            print("\n--- Extraction completed successfully ---")
        else:
            print("No text was extracted. The PDF may be scanned or image-based.")

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
    except Exception as error:
        print(f"Could not read the PDF: {error}")