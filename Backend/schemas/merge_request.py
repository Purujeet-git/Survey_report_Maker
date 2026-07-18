from pydantic import BaseModel
from typing import Optional,Dict,Any

class MergeRequest(BaseModel):
    policy_data: Optional[Dict[str,Any]] = None
    rc_data: Optional[Dict[str,Any]] = None
    dl_data: Optional[Dict[str,Any]] = None