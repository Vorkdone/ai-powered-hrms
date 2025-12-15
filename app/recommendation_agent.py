def recommend(policy_checks: list, substitutes: list):
    # Enforce immediate rejection if any policy check failed
    failing = [c for c in policy_checks if c.get("result") == "fail"]
    if failing:
        failing_reason = failing[0].get("reason", "Policy check failed")
        return {
            "action": "reject",
            "confidence": 0.9,
            "justification": failing_reason,
            "suggested_substitutes": [],
        }

    # If no failing checks, ensure substitutes exist for approval
    if not substitutes:
        return {
            "action": "reject",
            "confidence": 0.85,
            "justification": "No substitute teachers available on requested date",
            "suggested_substitutes": [],
        }

    return {
        "action": "approve",
        "confidence": 0.9,
        "justification": "Leave balance sufficient and substitutes available",
        "suggested_substitutes": substitutes[:3],
    }
