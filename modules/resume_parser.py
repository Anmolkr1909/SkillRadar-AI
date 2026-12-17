
from pypdf import PdfReader


def extract_resume_text(pdf_file):
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        reader = PdfReader(pdf_file)

        extracted_text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        extracted_text = extracted_text.strip()

        if not extracted_text:
            return None, "No readable text found in this PDF."

        return extracted_text, None

    except Exception as error:
        return None, f"Could not read PDF: {error}"


