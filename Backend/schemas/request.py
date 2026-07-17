# schemas/request.py

from pydantic import BaseModel
from typing import Optional


class ExtractionRequest(BaseModel):
    extract_all_pages: Optional[bool] = True