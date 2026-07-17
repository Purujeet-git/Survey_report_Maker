# utils/json_utils.py

import json
import re
from typing import Dict, Any


def clean_json_response(
    response_text: str
) -> str:
    """
    Remove markdown blocks and extra text
    from Gemini responses.
    """

    response_text = response_text.strip()

    # Remove ```json
    response_text = re.sub(
        r"```json",
        "",
        response_text,
        flags=re.IGNORECASE
    )

    # Remove ```
    response_text = re.sub(
        r"```",
        "",
        response_text
    )

    response_text = response_text.strip()

    return response_text


def extract_json_string(
    response_text: str
) -> str:
    """
    Extract JSON object from a response.
    """

    match = re.search(
        r"\{.*\}",
        response_text,
        re.DOTALL
    )

    if not match:
        raise ValueError(
            "No JSON found in response."
        )

    return match.group(0)


def parse_json_response(
    response_text: str
) -> Dict[str, Any]:
    """
    Clean and convert Gemini response
    into Python dictionary.
    """

    cleaned_text = clean_json_response(
        response_text
    )

    json_string = extract_json_string(
        cleaned_text
    )

    return json.loads(
        json_string
    )
    
def safe_parse_json(
    response_text: str
):
    """
    Safely parse JSON.
    """

    try:
        return parse_json_response(
            response_text
        )

    except Exception:
        return {}