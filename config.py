from pathlib import Path

# ---------------------------------------------------
# Base Directory
# ---------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------
# Upload Settings
# ---------------------------------------------------

UPLOAD_FOLDER = BASE_DIR / "uploads"

PDF_IMAGE_FOLDER = UPLOAD_FOLDER / "pdf_pages"

# ---------------------------------------------------
# OCR Settings
# ---------------------------------------------------

OCR_LANGUAGE = ["en"]

USE_GPU = False

CONFIDENCE_THRESHOLD = 0.40

# ---------------------------------------------------
# Poppler
# ---------------------------------------------------

POPPLER_PATH = r"C:\poppler\poppler-26.02.0\Library\bin"