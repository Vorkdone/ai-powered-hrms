from __future__ import annotations

from typing import Optional
import asyncio
import logging

from twilio.rest import Client as TwilioClient
from twilio.base.exceptions import TwilioRestException

from app.config import Settings, get_settings


logger = logging.getLogger(__name__)


class Notifier:
    """Notifier for outbound messages (WhatsApp via Twilio).

    Provides a synchronous `send_whatsapp` for backward compatibility and
    an `async_send_whatsapp` helper for async codepaths.
    """

    def __init__(self, settings: Optional[Settings] = None) -> None:
        self.settings = settings or get_settings()
        self.client = TwilioClient(self.settings.twilio_account_sid, self.settings.twilio_auth_token)

    def _normalize_from(self) -> str:
        f = (self.settings.twilio_whatsapp_from or "").strip()
        if f and not f.lower().startswith("whatsapp:"):
            return f"whatsapp:{f}"
        return f

    def send_whatsapp(self, to_phone: str, message: str) -> Optional[str]:
        """Send a WhatsApp message synchronously.

        Returns the Twilio SID string on success, or `None` on failure.
        """
        from_phone = self._normalize_from()
        try:
            resp = self.client.messages.create(from_=from_phone, to=to_phone, body=message)
            sid = getattr(resp, "sid", None)
            logger.info("Sent WhatsApp message to %s sid=%s", to_phone, sid)
            return sid
        except TwilioRestException as e:
            logger.error("Twilio error sending WhatsApp to %s: %s", to_phone, e)
            return None
        except Exception as e:
            logger.exception("Unexpected error sending WhatsApp to %s", to_phone)
            return None

    async def async_send_whatsapp(self, to_phone: str, message: str) -> Optional[str]:
        """Async wrapper around `send_whatsapp` using the default executor."""
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self.send_whatsapp, to_phone, message)


