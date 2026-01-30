"""API routes for document processing."""

import os
import json
import tempfile
from flask import Blueprint, request, jsonify
import config
from app.services import extract_text_from_pdf, extract_data

api = Blueprint("api", __name__)


@api.route("/process", methods=["POST"])
def process_document():
    """
    Process an uploaded PDF document.
    
    Expects: multipart/form-data with 'file' field containing PDF
    Returns: JSON with extracted data
    """
    # Validate file presence
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files["file"]
    
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400
    
    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported"}), 400
    
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        file.save(tmp.name)
        tmp_path = tmp.name
    
    try:
        # Step 1: OCR
        text = extract_text_from_pdf(tmp_path)
        if not text:
            return jsonify({"error": "Failed to extract text from PDF"}), 500
        
        # Step 2: LLM Extraction
        data = extract_data(text)
        if not data:
            return jsonify({"error": "Failed to extract data from document"}), 500
        
        print(r"Data: ", data)  
        # Step 3: Prepare output
        output_data = {
            "uuid": data.get("uuid", ""),
            "beneficiary_name": data.get("beneficiary_name", ""),
            "cnic_number": data.get("cnic_number", ""),
            "mobile_no": data.get("mobile_no", ""),
            "gender": data.get("gender", "")
        }
        
        # Step 4: Determine output filename
        cert_ref = data.get("certificate_reference_no", "")
        if not cert_ref:
            cert_ref = os.path.splitext(file.filename)[0]
        
        # Sanitize filename
        safe_cert_ref = "".join(
            c if c.isalnum() or c in "-_" else "_" for c in str(cert_ref)
        )
        output_filename = f"{safe_cert_ref}.json"
        output_path = os.path.join(config.OUTPUT_DIR, output_filename)
        
        # Step 5: Save JSON output
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        return jsonify({
            "success": True,
            "output_file": output_filename,
            "data": output_data
        })
    
    finally:
        # Cleanup temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


@api.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "healthy"})
