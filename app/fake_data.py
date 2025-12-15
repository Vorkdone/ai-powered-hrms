# app/fake_data.py

# -------------------------------------------------
# Employees
# -------------------------------------------------
EMPLOYEES = {
    "whatsapp:+919876543210": {"employee_id": 42, "name": "Ravi Kumar", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000001": {"employee_id": 1, "name": "A. Kumar", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000002": {"employee_id": 2, "name": "S. Reddy", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000003": {"employee_id": 3, "name": "P. Sharma", "role": "Teacher", "department": "Science"},
    "whatsapp:+919800000004": {"employee_id": 4, "name": "N. Verma", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000005": {"employee_id": 5, "name": "K. Rao", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000006": {"employee_id": 6, "name": "M. Das", "role": "Teacher", "department": "Science"},
    "whatsapp:+919800000007": {"employee_id": 7, "name": "R. Singh", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000008": {"employee_id": 8, "name": "T. Iyer", "role": "Teacher", "department": "Maths"},
    "whatsapp:+919800000009": {"employee_id": 9, "name": "V. Patel", "role": "Teacher", "department": "Maths"},
}

# -------------------------------------------------
# Leave Balance (Base entitlement remaining)
# -------------------------------------------------
LEAVE_BALANCE = {
    42: {"sick": 2, "casual": 4},
    1: {"sick": 3, "casual": 2},
    2: {"sick": 1, "casual": 5},
    3: {"sick": 4, "casual": 3},
    4: {"sick": 2, "casual": 1},
    5: {"sick": 5, "casual": 4},
    6: {"sick": 0, "casual": 2},
    7: {"sick": 3, "casual": 3},
    8: {"sick": 2, "casual": 5},
    9: {"sick": 1, "casual": 4},
}

# -------------------------------------------------
# Timetable (who is busy when)
# -------------------------------------------------
TIMETABLE = {
    42: [
        {"date": "2025-12-20", "class": "10A", "period": 3},
        {"date": "2025-12-20", "class": "9B", "period": 5},
    ],
    1: [
        {"date": "2025-12-20", "class": "8A", "period": 2},
    ],
    2: [
        {"date": "2025-12-20", "class": "9A", "period": 1},
    ],
    3: [
        {"date": "2025-12-20", "class": "10C", "period": 4},
    ],
    4: [],
    5: [
        {"date": "2025-12-20", "class": "7B", "period": 3},
    ],
    6: [],
    7: [
        {"date": "2025-12-20", "class": "8C", "period": 5},
    ],
    8: [],
    9: [],
}

# -------------------------------------------------
# Past Leaves (what they already used)
# -------------------------------------------------
PAST_LEAVES = {
    42: [
        {"date": "2025-10-10", "type": "sick"},
        {"date": "2025-11-01", "type": "casual"},
    ],
    1: [
        {"date": "2025-09-15", "type": "casual"},
    ],
    2: [
        {"date": "2025-08-10", "type": "sick"},
        {"date": "2025-10-05", "type": "sick"},
    ],
    3: [],
    4: [
        {"date": "2025-07-20", "type": "casual"},
    ],
    5: [],
    6: [
        {"date": "2025-09-01", "type": "sick"},
        {"date": "2025-09-02", "type": "sick"},
    ],
    7: [],
    8: [
        {"date": "2025-11-12", "type": "casual"},
    ],
    9: [],
}

# -------------------------------------------------
# Policies (Fake RAG source)
# -------------------------------------------------
POLICIES = [
    {
        "id": "leave_policy_v1",
        "category": "leave",
        "excerpt": "Employees are entitled to 5 sick leaves per year. Medical reason required if more than 2 consecutive days.",
    }
]
