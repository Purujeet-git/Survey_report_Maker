# utils/file_utils.py

import uuid
from pathlib import Path
from fastapi import UploadFile
import shutil

from config import (
    UPLOAD_DIR,
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE
)

UPLOAD_DIR = Path(
    "uploads"
)


UPLOAD_DIR.mkdir(
    exist_ok=True
)

def generate_filename(filename: str) -> str:
    """
    Generate a unique filename while preserving extension.
    """

    extension = Path(filename).suffix.lower()

    unique_name = (
        f"{uuid.uuid4().hex}{extension}"
    )

    return unique_name


def validate_extension(filename: str) -> bool:
    """
    Check whether uploaded file extension is allowed.
    """

    extension = Path(filename).suffix.lower()

    return extension in ALLOWED_EXTENSIONS


async def validate_file_size(
    file: UploadFile
) -> bool:
    """
    Validate file size.
    """

    contents = await file.read()

    size = len(contents)

    await file.seek(0)

    return size <= MAX_FILE_SIZE


async def save_upload_file(
    file: UploadFile
) -> Path:
    """
    Save uploaded file and return its path.
    """

    filename = generate_filename(
        file.filename
    )

    file_path = (
        UPLOAD_DIR / filename
    )

    contents = await file.read()

    with open(
        file_path,
        "wb"
    ) as buffer:
        buffer.write(contents)

    await file.seek(0)

    return file_path


def delete_file(
    file_path: Path
) -> None:
    """
    Delete temporary file.
    """

    if file_path.exists():
        file_path.unlink()


def is_pdf(
    file_path: Path
) -> bool:
    """
    Check if file is a PDF.
    """

    return (
        file_path.suffix.lower()
        == ".pdf"
    )


def is_image(
    file_path: Path
) -> bool:
    """
    Check if file is an image.
    """

    return (
        file_path.suffix.lower()
        in {
            ".jpg",
            ".jpeg",
            ".png",
            ".webp"
        }
    )