from fastapi import (APIRouter,UploadFile,File,BackgroundTasks)
from fastapi.responses import ( FileResponse )
from schemas.merge_request import MergeRequest
from services.merge_service import merge_documents
from utils.file_utils import (
    save_upload_file,
    delete_file
)

from services.extraction_service import (
    extract_document
)

from services.report_service import (
    generate_docx_report
)

router = APIRouter()


@router.post("/merge")
async def merge_report(
    payload: MergeRequest
):

    merged = merge_documents(
        policy_data=payload.policy_data,
        rc_data=payload.rc_data,
        dl_data=payload.dl_data
    )

    return {
        "success": True,
        "message":
            "Documents merged successfully.",
        **merged
    }
    
print("GENERATE ROUTE CALLED")
    
@router.post(
    "/generate"
)
async def generate_report(
    background_tasks:BackgroundTasks,
    policy_file:
        UploadFile = File(None),
        
    rc_file:
        UploadFile = File(None),
        
    dl_file:
        UploadFile = File(None)
) :
    
    policy_data = None
    rc_data = None
    dl_data = None
    
    if policy_file:

        policy_path = await save_upload_file(
            policy_file
        )

        policy_data = extract_document(
            policy_path,
            "policy"
        )


    if rc_file:

        rc_path = await save_upload_file(
            rc_file
        )

        rc_data = extract_document(
            rc_path,
            "rc"
        )


    if dl_file:

        dl_path = await save_upload_file(
            dl_file
        )

        dl_data = extract_document(
            dl_path,
            "driving_license"
        )
        
    print(policy_data)
    print(rc_data)
    print(dl_data)
    print(type(policy_data))
    print(type(rc_data))
    print(type(dl_data))
            
    merged = merge_documents(
        policy_data["data"] if policy_data else None,
        rc_data["data"] if rc_data else None,
        dl_data["data"] if dl_data else None
    )
    
    output_path = (
        generate_docx_report(
            merged["data"]
        )
    )
    
    background_tasks.add_task(delete_file,output_path)
    
    if policy_file:
        background_tasks.add_task(delete_file, policy_path)

    if rc_file:
        background_tasks.add_task(delete_file, rc_path)

    if dl_file:
        background_tasks.add_task(delete_file, dl_path)
    
    return FileResponse(
        output_path,
        filename=
            "Survey_Report.docx",
            
        media_type=
             "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        
        background=BackgroundTasks
    )
    
    