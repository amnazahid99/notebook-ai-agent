import os

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Output folder for generated PDFs
OUTPUT_DIR = os.path.join(BASE_DIR, "..", "outputs")

# PDF styling settings
PDF_SETTINGS = {
    "page_size": "A4",
    "font_name": "Helvetica",
    "font_size_body": 11,
    "font_size_h1": 20,
    "font_size_h2": 16,
    "font_size_h3": 13,
    "font_size_code": 9,
    "margin": 50,
}

# App settings
APP_TITLE = "Notebook to PDF AI Agent"
APP_VERSION = "1.0.0"
FASTAPI_HOST = "127.0.0.1"
FASTAPI_PORT = 8000