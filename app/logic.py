# app/logic.py
from app.fake_data import EMPLOYEES, TIMETABLE

def find_available_substitutes(employee_id: int, department: str, date: str | None):
    if not date:
        return []

    substitutes = []

    for phone, emp in EMPLOYEES.items():
        if emp["employee_id"] == employee_id:
            continue

        if emp["department"] != department:
            continue

        # Check if substitute has a class on same date
        busy = any(
            t["date"] == date
            for t in TIMETABLE.get(emp["employee_id"], [])
        )

        if not busy:
            substitutes.append({
                "id": emp["employee_id"],
                "name": emp["name"]
            })

    return substitutes
