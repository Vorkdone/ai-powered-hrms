def run_policy_checks(balance: dict, past_leaves: list, substitutes: list):
    checks = []

    # Leave balance
    if balance.get("sick", 0) > 0:
        checks.append({
            "rule": "sick_leave_balance",
            "result": "pass",
            "reason": "Sick leave balance available"
        })
    else:
        checks.append({
            "rule": "sick_leave_balance",
            "result": "fail",
            "reason": "No sick leave remaining"
        })

    # Substitute availability
    if substitutes:
        checks.append({
            "rule": "substitute_availability",
            "result": "pass",
            "reason": "Substitutes available"
        })
    else:
        checks.append({
            "rule": "substitute_availability",
            "result": "fail",
            "reason": "No substitute available for requested date"
        })

    return checks
