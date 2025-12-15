from app.fake_data import POLICIES

def retrieve_policies(intent: str):
    return [
        {
            "source_type": "policy",
            "id": p["id"],
            "excerpt": p["excerpt"],
        }
        for p in POLICIES
        if intent in p["category"]
    ]
