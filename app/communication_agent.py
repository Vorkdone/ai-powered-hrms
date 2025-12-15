def build_messages(request_id: int):
    return {
        "for_authority": (
            f"Leave request #{request_id}. "
            f"Reply approve {request_id} / reject {request_id}"
        ),
        "for_employee": (
            f"Your leave request #{request_id} is pending approval."
        ),
    }
