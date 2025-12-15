from __future__ import annotations

import re
import time
from dataclasses import dataclass
from typing import Optional
from datetime import datetime

import dateparser

from app.rag import retrieve_policies
from app.context_agent import build_context
from app.policy_agent import run_policy_checks
from app.recommendation_agent import recommend
from app.communication_agent import build_messages
from app.fake_data import PAST_LEAVES
from app.logic import find_available_substitutes


# -------------------------------------------------
# Intent model
# -------------------------------------------------
@dataclass
class Intent:
    type: str
    entity: Optional[str] = None


# -------------------------------------------------
# Agentic Orchestrator (NO LLM)
# -------------------------------------------------
class SimpleAIAgent:
    """
    Agentic HRMS Brain (Demo)

    Intent → Context → Policy → Substitute → Recommendation → Communication
    """

    LEAVE_PATTERNS = [re.compile(r"\b(leave|sick|vacation)\b", re.IGNORECASE)]
    APPROVE_PATTERN = re.compile(r"^approve\s+(\d+)", re.IGNORECASE)
    REJECT_PATTERN = re.compile(r"^reject\s+(\d+)", re.IGNORECASE)

    # -----------------------------
    # Intent detection
    # -----------------------------
    def detect_intent(self, text: str) -> Intent:
        text = text.strip()

        if self.APPROVE_PATTERN.search(text):
            return Intent(type="approve")
        if self.REJECT_PATTERN.search(text):
            return Intent(type="reject")
        if any(p.search(text) for p in self.LEAVE_PATTERNS):
            return Intent(type="leave")

        return Intent(type="unknown")

    # -----------------------------
    # Entry point
    # -----------------------------
    async def process_message(self, from_number: str, message_body: str) -> dict:
        intent = self.detect_intent(message_body)

        if intent.type == "leave":
            return await self._orchestrate_leave(from_number, message_body)

        return {
            "intent": intent.type,
            "message": "Command received. Awaiting processing."
        }

    # -----------------------------
    # Leave orchestration
    # -----------------------------
    def extract_date(self, text: str) -> str | None:
        parsed = dateparser.parse(text, settings={"PREFER_DATES_FROM": "future"})
        if parsed:
            return parsed.date().isoformat()

        # fallback for short month-day like 'Dec 22'
        m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2})", text, re.I)
        if m:
            parsed = dateparser.parse(m.group(0), settings={"PREFER_DATES_FROM": "future"})
            if parsed:
                return parsed.date().isoformat()

        return None 

    async def _orchestrate_leave(self, from_number: str, message_body: str) -> dict:
        request_id = int(time.time())
        received_at = datetime.utcnow().isoformat()

        date_str = self.extract_date(message_body)

        # ---------- Context ----------
        context = build_context(from_number, date_str)

        # ---------- Identity Guardrail ----------
        if not context or not context.get("employee_id"):
            return {
                "request_id": request_id,
                "intent": "leave",
                "entities": {"reason": message_body, "date": date_str},
                "context": context,
                "policy_checks": [],
                "recommendation": {
                    "action": "request_more_info",
                    "confidence": 0.95,
                    "justification": "Employee identity not verified",
                    "suggested_substitutes": [],
                },
                "communication": {
                    "for_authority": "Leave request received but employee not verified.",
                    "for_employee": "Please confirm your registered WhatsApp number or share employee ID.",
                },
                "sources": [],
                "requires_manual_review": True,
                "explainability": [
                    "Leave intent detected",
                    "Employee lookup failed",
                    "Policy checks skipped",
                ],
                "meta": {
                    "from": from_number,
                    "received_at": received_at,
                    "webhook_id": f"demo-{request_id}",
                },
            }

        # ---------- RAG ----------
        sources = retrieve_policies("leave")

        # ---------- Policy Inputs ----------
        balance = context["leave_balance"]
        past_leaves = PAST_LEAVES.get(context["employee_id"], [])

        # ---------- Substitute Discovery ----------
        substitutes = find_available_substitutes(
            employee_id=context["employee_id"],
            department=context["department"],
            date=date_str,
        )

        # ---------- Policy Checks ----------
        policy_checks = run_policy_checks(
            balance=balance,
            past_leaves=past_leaves,
            substitutes=substitutes,
        )

        # ---------- Recommendation ----------
        recommendation = recommend(policy_checks, substitutes)

        # ---------- Communication ----------
        communication = build_messages(request_id)

        # If recommendation is not approval, mask substitutes to avoid leaking choices
        if recommendation.get("action") != "approve":
            substitutes = []

        # ---------- Manual Review ----------
        requires_manual_review = (
            recommendation["action"] != "approve"
            or not substitutes
        )

        # ---------- Explainability ----------
        explainability = [
            "Intent classified as leave request",
            "Employee context resolved",
            "Policy checks evaluated",
            (
                f"Substitutes available: {[s['name'] for s in substitutes]}"
                if substitutes and recommendation["action"] == "approve"
                else "Substitutes ignored due to leave rejection"
            ),
            f"Recommendation: {recommendation['action']}",
        ]

        # ---------- Final Output ----------
        return {
            "request_id": request_id,
            "intent": "leave",
            "entities": {"reason": message_body, "date": date_str},
            "context": context,
            "policy_checks": policy_checks,
            "recommendation": recommendation,
            "communication": communication,
            "sources": sources,
            "requires_manual_review": requires_manual_review,
            "explainability": explainability,
            "meta": {
                "from": from_number,
                "received_at": received_at,
                "webhook_id": f"demo-{request_id}",
            },
        }
