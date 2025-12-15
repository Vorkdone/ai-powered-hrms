import json
from fastapi.testclient import TestClient

from app.main import create_app


def test_simulate_whatsapp_returns_json_shape(monkeypatch):
    app = create_app()
    client = TestClient(app)

    payload = {"from": "+919812345678", "body": "I need leave on Dec 20 for fever"}

    # Prevent database and notifier side-effects by monkeypatching LeaveService.process_incoming_message
    from app.handlers import LeaveService


    async def fake_process_incoming_message(self, from_number, message_body):
        return {"message": "dry-run", "from": from_number, "body": message_body}


    monkeypatch.setattr(LeaveService, "process_incoming_message", fake_process_incoming_message)

    resp = client.post("/simulate/whatsapp", data=json.dumps(payload), headers={"Content-Type": "application/json"})
    assert resp.status_code == 200
    data = resp.json()
    assert "message" in data
    assert data.get("from") == payload["from"]
