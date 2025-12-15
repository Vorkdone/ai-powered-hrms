from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import JSONResponse, PlainTextResponse
from pydantic import BaseModel

from app.config import get_settings, Settings
from app.handlers import LeaveService
from app.ai_agent import SimpleAIAgent
from app.utils import verify_twilio_request


# -------------------------------------------------
# Router
# -------------------------------------------------
router = APIRouter()


# -------------------------------------------------
# Pydantic Models (MUST be above routes)
# -------------------------------------------------
from pydantic import BaseModel, Field


class SimulateWhatsAppRequest(BaseModel):
    From: str = Field(alias="from")
    Body: str = Field(alias="body")

    class Config:
        populate_by_name = True


# -------------------------------------------------
# Health
# -------------------------------------------------
@router.get("/health", tags=["health"])
async def health() -> dict:
    return {"status": "healthy"}


# -------------------------------------------------
# Twilio Webhook (real WhatsApp)
# -------------------------------------------------
@router.post("/webhooks/twilio/whatsapp", tags=["webhooks"])
async def twilio_whatsapp_webhook(
    request: Request,
    settings: Settings = Depends(get_settings),
):
    if not settings.twilio_skip_signature and not await verify_twilio_request(request, settings):
        return PlainTextResponse(
            "Invalid signature",
            status_code=status.HTTP_403_FORBIDDEN,
        )

    form = await request.form()
    from_number = str(form.get("From", ""))
    body = str(form.get("Body", "")).strip()

    agent = SimpleAIAgent()
    result = await agent.process_message(
        from_number=from_number,
        message_body=body,
    )
    return JSONResponse(result)


# -------------------------------------------------
# Simulate WhatsApp (DEV)
# -------------------------------------------------
@router.post("/simulate/whatsapp", tags=["simulate"])
async def simulate_whatsapp(
    payload: SimulateWhatsAppRequest,
):
    agent = SimpleAIAgent()

    result = await agent.process_message(
        from_number=payload.From,
        message_body=payload.Body.strip(),
    )

    return JSONResponse(result)



# -------------------------------------------------
# Export router for main.py
# -------------------------------------------------
api_router = router
