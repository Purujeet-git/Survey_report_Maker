from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    BackgroundTasks
)

from services.extraction_service import (
    extract_document
)


from utils.file_utils import (
    validate_extension,
    validate_file_size,
    save_upload_file,
    delete_file
)


router = APIRouter()


@router.get("/health")
def health():

    return {
        "success": True,
        "message":
            "Document extraction service is running."
    }
    
    
@router.post("/extract")
async def extract(
    file: UploadFile = File(...),
    document_type: str = Form(...)
):
    
    document_type = (
        document_type
        .lower()
        .strip()
    )
    
    supported_documents = {
        "policy",
        "rc",
        "driving_license"
    }

    if (
        document_type
        not in supported_documents
    ):

        return {
            "success": False,
            "message":
                "Unsupported document type."
        }
        
    validate_extension(
        file.filename
    )
    
    validate_file_size(
        file
    )
    
    saved_path = (
        await save_upload_file(
            file
        )
    )    
    
    try:

        result = (
            extract_document(
                Path(saved_path),
                document_type
            )
        )

        return result
    
    finally:

        delete_file(
            saved_path
        )
        
@router.post("/extract")
async def extract(
    file: UploadFile = File(...),
    document_type: str = Form(...)
):

    document_type = (
        document_type
        .lower()
        .strip()
    )

    supported_documents = {
        "policy",
        "rc",
        "driving_license"
    }

    if (
        document_type
        not in supported_documents
    ):

        return {
            "success": False,
            "message":
                "Unsupported document type."
        }

    validate_extension(
        file.filename
    )

    validate_file_size(
        file
    )

    saved_path = (
        await save_upload_file(
            file
        )
    )

    try:

        return (
            extract_document(
                Path(saved_path),
                document_type
            )
        )

    finally:

        delete_file(
            saved_path
        )
        
        