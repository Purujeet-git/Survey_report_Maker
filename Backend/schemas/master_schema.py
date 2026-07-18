from pydantic import BaseModel
from typing import Optional


class MasterDocumentData(
    BaseModel
):

    owner_name: Optional[str] = None
    owner_address: Optional[str] = None
    father_name: Optional[str] = None

    vehicle_number: Optional[str] = None
    vehicle_make_model: Optional[str] = None
    registration_date: Optional[str] = None
    engine_number: Optional[str] = None
    chassis_number: Optional[str] = None
    fuel_type: Optional[str] = None
    vehicle_class: Optional[str] = None
    manufacturing_year: Optional[str] = None
    seating_capacity: Optional[str] = None
    financer_name: Optional[str] = None

    driver_name: Optional[str] = None
    driving_license_number: Optional[str] = None
    date_of_birth: Optional[str] = None
    dl_issue_date: Optional[str] = None
    dl_validity: Optional[str] = None
    issuing_authority: Optional[str] = None
    vehicle_classes: Optional[str] = None
    blood_group: Optional[str] = None

    policy_number: Optional[str] = None
    claim_number: Optional[str] = None
    insurer_name: Optional[str] = None
    policy_start_date: Optional[str] = None
    policy_end_date: Optional[str] = None
    premium_amount: Optional[str] = None
    idv: Optional[str] = None