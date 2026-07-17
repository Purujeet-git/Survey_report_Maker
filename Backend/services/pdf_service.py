# services/pdf_service.py

from pathlib import Path
from typing import List

from pdf2image import convert_from_path

from config import UPLOAD_DIR


def convert_pdf_to_images(
    pdf_path: Path
) -> List[Path]:
    """
    Convert all PDF pages into images.
    """

    pages = convert_from_path(
        pdf_path
    )

    image_paths = []

    for index, page in enumerate(
        pages,
        start=1
    ):
        image_path = (
            UPLOAD_DIR /
            f"{pdf_path.stem}_page_{index}.jpg"
        )

        page.save(
            image_path,
            format="JPEG",
            quality=90
        )

        image_paths.append(
            image_path
        )

    return image_paths


def get_pdf_page_count(
    pdf_path: Path
) -> int:
    """
    Return number of pages.
    """

    pages = convert_from_path(
        pdf_path,
        first_page=1,
        last_page=1
    )

    return len(
        convert_from_path(pdf_path)
    ) 