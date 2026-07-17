# services/extraction_service.py

from pathlib import Path
from typing import Dict, Any, List

from services.image_service import (
    process_image
)

from services.pdf_service import (
    convert_pdf_to_images
)

from services.gemini_service import (
    extract_document_data
)

from utils.file_utils import (
    is_image,
    is_pdf,
    delete_file
)

def merge_page_results(
    results: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Merge multiple page results.
    """

    merged = {}

    for result in results:

        for key, value in result.items():

            if (
                value is not None
                and value != ""
            ):
                if (
                    key not in merged
                    or merged[key] in [
                        None,
                        ""
                    ]
                ):
                    merged[key] = value

    return merged


def extract_from_image(
    image_path: Path,
    document_type: str
) -> Dict[str, Any]:

    try:

        processed_path = (
            process_image(
                image_path
            )
        )

        data = (
            extract_document_data(
                processed_path,
                document_type
            )
        )

        return {
            "success": True,
            "message":
                f"{document_type} extracted successfully.",
            "data": data
        }

    except Exception as e:

        return {
            "success": False,
            "message":
                f"{document_type} extraction failed.",
            "error": str(e),
            "data": {}
        }
        
def extract_from_pdf(
    pdf_path: Path,
    document_type: str
) -> Dict[str, Any]:

    page_images = (
        convert_pdf_to_images(
            pdf_path
        )
    )

    page_results = []

    try:

        for image_path in page_images:

            processed_path = (
                process_image(
                    image_path
                )
            )

            data = (
                extract_document_data(
                    processed_path,
                    document_type
                )
            )

            page_results.append(
                data
            )

        merged = (
            merge_page_results(
                page_results
            )
        )

        return {
            "success": True,
            "message":
                f"{document_type} extracted successfully.",
            "data": merged
        }

    except Exception as e:

        return {
            "success": False,
            "message":
                f"{document_type} extraction failed.",
            "error": str(e),
            "data": {}
        }

    finally:

        for image in page_images:

            delete_file(
                image
            )
            
SUPPORTED_DOCUMENTS = {
    "policy",
    "rc",
    "driving_license"
}


def extract_document(
    file_path: Path,
    document_type: str
) -> Dict[str, Any]:

    document_type = (
        document_type
        .lower()
        .strip()
    )

    if (
        document_type
        not in SUPPORTED_DOCUMENTS
    ):
        return {
            "success": False,
            "message":
                "Unsupported document type.",
            "data": {}
        }

    if is_image(file_path):

        return (
            extract_from_image(
                file_path,
                document_type
            )
        )

    if is_pdf(file_path):

        return (
            extract_from_pdf(
                file_path,
                document_type
            )
        )

    return {
        "success": False,
        "message":
            "Unsupported file type.",
        "data": {}
    }