# AI-Powered HRMS — Local README

Quick start and dev notes for the WhatsApp-based HRMS demo.

## Prerequisites
- Python 3.11+ (recommended)
- Create and activate a virtualenv (example below uses PowerShell)
- Twilio account (WhatsApp sandbox or business number)
- Supabase or PostgreSQL connection (optional for dry-run)

## Recommended env vars (.env)
Create a `.env` file in the project root with the following values:

```
APP_ENV=development
LOG_LEVEL=INFO

# Supabase
SUPABASE_URL=https://your-supabase-url
SUPABASE_ANON_KEY=your_anon_key
SUPABASE_SERVICE_KEY=your_service_key

# Twilio (use WhatsApp sandbox or business number)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886

# Optional
OPENAI_API_KEY=sk-...
MODEL=gpt-4o
```

## Run locally (PowerShell)
Activate venv and run the app with Uvicorn:

```powershell
& ".venv/Scripts/Activate.ps1"
$env:PYTHONPATH = "."
uvicorn app.main:app --reload --port 8000
```

API will be available at `http://localhost:8000`.

## Simulate WhatsApp message (dev)
Use the `POST /simulate/whatsapp` endpoint to run the demo flow without Twilio. Replace the `from` phone with a teacher phone number present in your DB or use a test value.

PowerShell example:
```powershell
curl -X POST http://localhost:8000/simulate/whatsapp -H "Content-Type: application/json" -d '{"from":"+919812345678","body":"I need leave on Dec 20 for fever"}'
```

Expected behavior:
- The simulate route will call `LeaveService.process_incoming_message()`
- If DB is configured, a leave row will be inserted and HOD notified via Twilio
- If DB is not configured, calls may fail — use test phone values or configure `supabase` settings

## Twilio webhook
When ready to receive real WhatsApp messages from Twilio, configure Twilio's webhook URL to:

```
https://<your-host>/webhooks/twilio/whatsapp
```

Note: By default the app verifies Twilio signatures. For local testing you can set `TWILIO_SKIP_SIGNATURE=true` in `.env`.

## Dry-run / Troubleshooting
- To avoid DB writes during development, temporarily mock or stub `app.database.get_db` or run with a local SQLite shim.
- Check logs for Twilio errors — `app/notifier.py` now logs Twilio failures.

## Next steps
- Implement RAG + agentic flows in `app/ai_agent.py` and introduce a RAG retriever service.
- Add unit tests for `LeaveService` and `notifier`.

---
If you want, I can now:
- add an env example file (`.env.example`)
- add a small test that calls `/simulate/whatsapp` and asserts JSON shape
- draft the system prompt for agent orchestration
# AI-Powered HRMS (FastAPI + Supabase + Twilio WhatsApp)

A lightweight backend to manage leave workflows, substitute allocation, and notifications via WhatsApp.

## Quickstart

1. Create a virtualenv and install deps:
   ```bash
   python -m venv .venv
   .venv/Scripts/activate  # Windows PowerShell
   pip install -r requirements.txt
   ```

2. Copy environment variables:
   ```bash
   copy .env.example .env
   ```
   Fill values: Supabase URL/keys, Twilio SID/token/WhatsApp from, webhook URL.

3. Run dev server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

4. Healthcheck: `GET /health` or root `/`.

## Endpoints
- `POST /webhooks/twilio/whatsapp` — Twilio inbound webhook (WhatsApp messages)

## Environment
- `SUPABASE_URL`, `SUPABASE_ANON_KEY` or `SUPABASE_SERVICE_KEY`
- `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_WHATSAPP_FROM`
- `TWILIO_WEBHOOK_URL` (public URL that Twilio calls)
- `OPENAI_API_KEY` (optional for advanced agent)

## Database
Apply schema to Supabase:
```sql
-- see supabase/schema.sql
```

## Conversation Examples
- Teacher: "I need leave on Oct 15 for one day."
- HOD: "approve 42 ravi,anu" or "reject 42"
- Substitute: "confirm 42"

## Notes
- Intent detection is a simple regex stub in `app/ai_agent.py`. Replace with LangChain/OpenAI.
- Twilio signature verification uses `TWILIO_AUTH_TOKEN` and `TWILIO_WEBHOOK_URL`.
- Substitute suggestion is naive; enhance using timetables/workload in DB.


