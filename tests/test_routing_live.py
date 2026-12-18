"""Live end-to-end routing tests for ticket_router (requires OPENAI_API_KEY)."""

import asyncio

import pytest
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from ticket_router.agent import root_agent

pytestmark = pytest.mark.live

APP_NAME = "ticket_router_live_test"
USER_ID = "live_test_user"

LIVE_CASES = [
    (
        "billing",
        "I was charged twice for my monthly subscription on invoice #4821. Please refund the duplicate charge.",
        "billing_agent",
    ),
    (
        "technical",
        "Our webhook integration has been returning 502 Bad Gateway errors since this morning's deployment.",
        "technical_agent",
    ),
    (
        "account",
        "Can you help me add three new team seats and update the primary admin email on our workspace?",
        "account_agent",
    ),
    (
        "general",
        "Does your platform support exporting quarterly usage reports to CSV, and is a dark mode planned?",
        "general_agent",
    ),
    (
        "security",
        "Urgent: someone leaked our production API keys on GitHub and we see unauthorized logins from unknown IPs!",
        "ticket_router",
    ),
]


async def _run_live_ticket(ticket_text: str) -> tuple[str | None, str, dict]:
    session_service = InMemorySessionService()
    runner = Runner(
        app_name=APP_NAME,
        agent=root_agent,
        session_service=session_service,
    )
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID)
    message = types.Content(role="user", parts=[types.Part(text=ticket_text)])

    final_author: str | None = None
    final_text = ""

    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=message,
    ):
        if event.author:
            final_author = event.author
        if event.content and event.content.parts:
            text_parts = [part.text for part in event.content.parts if getattr(part, "text", None)]
            if text_parts:
                final_text = "\n".join(text_parts)

    updated = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session.id,
    )
    return final_author, final_text, dict(updated.state) if updated else {}


@pytest.mark.parametrize("category,ticket_text,expected_author", LIVE_CASES)
def test_live_ticket_routing(category: str, ticket_text: str, expected_author: str) -> None:
    """Verify live routing for each ticket category and security fast-path escalation."""
    final_author, final_text, final_state = asyncio.run(_run_live_ticket(ticket_text))
    assert final_author == expected_author
    assert final_text.strip()
    if category == "security":
        assert final_state.get("escalated") is True
