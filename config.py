"""Configuration settings for the SPHF Document Processor API."""

import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Output directory for processed JSON files
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# Ollama LLM Configuration
OLLAMA_MODEL = "gemma3:1b"

# Target schema for extraction
TARGET_FIELDS = [
    "uuid",
    "beneficiary_name",
    "cnic_number",
    "mobile_no",
    "gender",
    "certificate_reference_no"
]
