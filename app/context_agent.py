from app.fake_data import EMPLOYEES, LEAVE_BALANCE, TIMETABLE

def build_context(from_number: str, date: str | None):
    emp = EMPLOYEES.get(from_number)

    if not emp:
        return {"employee_id": None}

    emp_id = emp["employee_id"]

    conflicts = [
        t for t in TIMETABLE.get(emp_id, [])
        if not date or t["date"] == date
    ]

    return {
        "employee_id": emp_id,
        "employee_name": emp["name"],
        "department": emp["department"],
        "leave_balance": LEAVE_BALANCE.get(emp_id, {}),
        "timetable_conflicts": conflicts,
    }
