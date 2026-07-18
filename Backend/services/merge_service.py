from schemas.master_schema import (
    MasterDocumentData
)

def get_first_non_empty(*values):

    for value in values:

        if(
            value is None
        ):
            continue
        
        if(
            isinstance(
                value,
                str
            )
        ):
            value = value.strip()
            
            if value.lower() in [
                "",
                "N/A",
                "null",
                "none"
            ]:
                continue
        return value

    return None


def merge_documents(
    policy_data=None,
    rc_data=None,
    dl_data=None
):
    
    print("This is policy",policy_data)
    print("This is",rc_data)
    print("This is DL",dl_data)
    
    master = MasterDocumentData()
    
    policy_data = policy_data or {}
    rc_data = rc_data or {}
    dl_data = dl_data or {}
    
    master.owner_name = (
        get_first_non_empty(
            rc_data.get(
                "owner_name"
            ),
            policy_data.get(
                "owner_name"
            ),
            policy_data.get(
                "policy_holder_name"
            )
        )
    )
    
    master.father_name = (
        get_first_non_empty(
            rc_data.get(
                "father_name"
            ),
            dl_data.get(
                "father_name"
            )
        )
    )
    
    master.registration_date = (
        get_first_non_empty(
            rc_data.get(
                "registration_date"
            ),
            policy_data.get(
                "vehicle_registration_date"
            )
        )
    )
    
    master.manufacturing_year = (
        get_first_non_empty(
            rc_data.get(
                "manufacturing_year"
            ),
            policy_data.get(
                "manufacturing_year"
            )
        )
    )
    
    master.seating_capacity = (
        get_first_non_empty(
            rc_data.get(
                "seating_capacity"
            ),
            policy_data.get(
                "seating_capacity"
            )
        )
    )
    
    master.date_of_birth = (
    dl_data.get(
        "date_of_birth"
    )
)

    master.dl_issue_date = (
        dl_data.get(
            "issue_date"
        )
    )

    master.dl_validity = (
        dl_data.get(
            "valid_upto"
        )
    )

    master.vehicle_classes = (
        dl_data.get(
            "vehicle_classes"
        )
    )

    master.issuing_authority = (
        dl_data.get(
            "issuing_authority"
        )
    )
    
    
    
    master.owner_address = (
        get_first_non_empty(
            rc_data.get(
                "owner_address"
            ),
            policy_data.get(
                "owner_address"
            ),
            policy_data.get(
                "policy_holder_address"
            ),
            dl_data.get(
                "driver_address"
            )
        )
    )
    
    master.vehicle_number = (
        get_first_non_empty(
            rc_data.get(
                "registration_number"
            ),
            policy_data.get(
                "vehicle_number"
            ),
            policy_data.get(
                "registration_number"
            )
        )
    )
    
    master.engine_number = (
        get_first_non_empty(
            rc_data.get(
                "engine_number"
            ),
            policy_data.get(
                "engine_number"
            )
        )
    )
    
    master.chassis_number = (
        get_first_non_empty(
            rc_data.get(
                "chassis_number"
            ),
            policy_data.get(
                "chassis_number"
            )
        )
    )
    
    
    master.driver_name = (
        dl_data.get(
            "driver_name"
        )
    )
    
    master.driving_license_number = (
        dl_data.get(
            "driving_license_number"
        )
    )
    
    master.policy_number = (
    policy_data.get(
        "policy_number"
    )
)

    master.insurer_name = (
        policy_data.get(
            "insurer_name"
        )
    )

    master.policy_start_date = (
        policy_data.get(
            "policy_start_date"
        )
    )

    master.policy_end_date = (
        policy_data.get(
            "policy_end_date"
        )
    )
    
    master.vehicle_make_model = (
        get_first_non_empty(
            rc_data.get(
                "vehicle_make_model"
            ),
            policy_data.get(
                "vehicle_make_model"
            )
        )
    )
    
    
    master.fuel_type = (
        get_first_non_empty(
            rc_data.get(
                "fuel_type"
            ),
            policy_data.get(
                "fuel_type"
            )
        )
    )
    
    master.financer_name = (
        get_first_non_empty(
            policy_data.get(
                "financer_name"
            ),
            rc_data.get(
                "financer_name"
            )
        )
    )
    
    missing_fields = []

    for field, value in (
        master.model_dump()
        .items()
    ):

        if value in [
            None,
            ""
        ]:

            missing_fields.append(
                field
            )
    
    
    return {
        "data":
            master.model_dump(),
        "missing_fields":
            missing_fields
    }