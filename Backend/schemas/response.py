# schemas/response.py

from typing import Optional
from pydantic import BaseModel


class PolicyData(BaseModel):
    policy_number: Optional[str] = None
    insurer_name: Optional[str] = None
    policy_holder_name: Optional[str] = None

    vehicle_number: Optional[str] = None
    vehicle_make_model: Optional[str] = None
    vehicle_registration_date: Optional[str] = None

    engine_number: Optional[str] = None
    chassis_number: Optional[str] = None

    policy_start_date: Optional[str] = None
    policy_end_date: Optional[str] = None

    premium_amount: Optional[str] = None
    idv: Optional[str] = None

    fuel_type: Optional[str] = None
    manufacturing_year: Optional[str] = None
    seating_capacity: Optional[str] = None
    cubic_capacity: Optional[str] = None

    nominee_name: Optional[str] = None
    financer_name: Optional[str] = None


class ExtractionResponse(BaseModel):
    success: bool
    message: str
    data: PolicyData