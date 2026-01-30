"""OCR service for extracting text from PDF documents."""

import pytesseract
from pdf2image import convert_from_path


def extract_text_from_pdf(pdf_path: str) -> str | None:
    """
    Extract text from PDF using OCR.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text or None if extraction fails
    """
    try:
        pages = convert_from_path(pdf_path)
        full_text = ""
        
        for i, page in enumerate(pages):
            text = pytesseract.image_to_string(page)
            full_text += f"\n--- Page {i+1} ---\n{text}"
        
        return full_text
    except Exception as e:
        print(f"OCR Error: {e}")
        return None
