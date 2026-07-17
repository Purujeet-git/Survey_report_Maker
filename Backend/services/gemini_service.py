from pathlib import Path
from typing import Dict, Any

from google import genai
from PIL import Image

from config import GEMINI_API_KEY
from utils.json_utils import safe_parse_json


client = genai.Client(
    api_key=GEMINI_API_KEY
)


POLICY_PROMPT = """
You are an expert insurance document extraction system.

Extract all information from the uploaded insurance policy.

IMPORTANT RULES:

1. Return ONLY valid JSON.
2. No markdown.
3. No explanation.
4. Missing values must be null.
5. Preserve formatting exactly.

Vehicle Number may appear as:
- Registration Number
- Vehicle Number
- Registration Mark
- Reg No

Policy Number may appear as:
- Policy Number
- Policy No
- Certificate Number

Policy Holder may appear as:
- Insured Name
- Customer Name
- Name of Insured

Return:

{
    "policy_number": null,
    "insurer_name": null,
    "policy_holder_name": null,
    "owner_address": null,
    "vehicle_number": null,
    "vehicle_make_model": null,
    "vehicle_registration_date": null,
    "engine_number": null,
    "chassis_number": null,
    "policy_start_date": null,
    "policy_end_date": null,
    "premium_amount": null,
    "idv": null,
    "fuel_type": null,
    "manufacturing_year": null,
    "seating_capacity": null,
    "cubic_capacity": null,
    "nominee_name": null,
    "financer_name": null
}
"""

RC_PROMPT = """
You are an expert Indian Registration Certificate extraction system.

Extract all information from the uploaded RC.

IMPORTANT RULES:

1. Return ONLY JSON.
2. Missing values must be null.
3. Preserve spacing exactly.
4. Address should be extracted completely.

Return:

{
    "registration_number": null,
    "owner_name": null,
    "father_name": null,
    "owner_address": null,
    "vehicle_make_model": null,
    "registration_date": null,
    "engine_number": null,
    "chassis_number": null,
    "fuel_type": null,
    "vehicle_class": null,
    "manufacturing_year": null,
    "seating_capacity": null,
    "financer_name": null
}
"""


DL_PROMPT = """
You are an expert Indian Driving License extraction system.

Extract all information from the uploaded driving license.

IMPORTANT RULES:

1. Return ONLY JSON.
2. Missing values must be null.
3. Extract complete address.
4. Preserve dates exactly.

Return:

{
    "driving_license_number": null,
    "driver_name": null,
    "father_name": null,
    "driver_address": null,
    "date_of_birth": null,
    "issue_date": null,
    "valid_upto": null,
    "issuing_authority": null,
    "vehicle_classes": null,
    "blood_group": null
}
"""


PROMPTS = {
    "policy": POLICY_PROMPT,
    "rc": RC_PROMPT,
    "driving_license": DL_PROMPT
}

def extract_document_data(
    image_path: Path,
    document_type: str
) -> Dict[str, Any]:
    
    
    if document_type not in PROMPTS:

        raise ValueError(
            f"Unsupported document type: {document_type}"
        )
    
    prompt = PROMPTS[
        document_type
    ]    
    
    image = (
        Image.open(image_path)
        .convert("RGB")
    )
    
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=[
            prompt,
            image
        ],
        config={
            "temperature": 0,
            "response_mime_type":
                "application/json"
        }
    )
    
    data = safe_parse_json(
        response.text
    )
    
    if not isinstance(
        data,
        dict
    ):

        raise ValueError(
            "Invalid Gemini response."
        )
        
    return data
    
    
    
def extract_document_data_safe(
    image_path: Path,
    document_type: str
):

    try:

        return {
            "success": True,
            "document_type":
                document_type,
            "data":
                extract_document_data(
                    image_path,
                    document_type
                )
        }

    except Exception as e:

        return {
            "success": False,
            "document_type":
                document_type,
            "error": str(e),
            "data": {}
        }