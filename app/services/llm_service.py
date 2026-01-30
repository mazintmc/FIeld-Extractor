"""LLM service for extracting structured data from document text."""

import json
import ollama
import config


def extract_data(text: str) -> dict | None:
    """
    Extract target fields from document text using LLM.
    
    Args:
        text: OCR-extracted text from document
        
    Returns:
        Dictionary with extracted fields or None if extraction fails
    """
    prompt = f"""Extract the following fields from this document. Return ONLY a JSON object.

REQUIRED FIELDS:
- uuid: The unique identifier
- beneficiary_name: Full name of the beneficiary
- cnic_number: The CNIC number (national ID)
- mobile_no: Mobile/phone number
- gender: Male or Female
- certificate_reference_no: The certificate reference number

If a field is not found, use empty string "".

--- DOCUMENT TEXT ---
{text}
"""
    
    try:
        response = ollama.chat(
            model=config.OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            format="json",
            options={"temperature": 0}
        )
        return json.loads(response["message"]["content"])
    except Exception as e:
        print(f"LLM Extraction Error: {e}")
        return None
