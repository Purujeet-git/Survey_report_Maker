# config.py

import os
from pathlib import Path
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


# Base Directory
BASE_DIR = Path(__file__).resolve().parent


# Upload Directory
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# Application Settings
APP_NAME = "Policy OCR API"
APP_VERSION = "1.0.0"


# Allowed File Types
ALLOWED_IMAGE_TYPES = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}

ALLOWED_PDF_TYPES = {
    ".pdf"
}

ALLOWED_EXTENSIONS = (
    ALLOWED_IMAGE_TYPES |
    ALLOWED_PDF_TYPES
)


# Maximum Upload Size (20 MB)
MAX_FILE_SIZE = 20 * 1024 * 1024