"""End-to-end evaluation script for the ticket_router pipeline."""

from __future__ import annotations

import asyncio
from pathlib import Path
import sys

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Ensure repository root is importable when invoked as `python scripts/evaluate.py`.
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from ticket_router.agent import root_agent

APP_NAME = "ticket_router_eval"
USER_ID = "eval_user"

TEST_TICKETS: list[tuple[str, str, str]] = [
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


async def run_ticket(
    runner: Runner,
    session_service: InMemorySessionService,
    ticket_text: str,
) -> tuple[str | None, str, dict]:
    """Run a single ticket through root_agent and return (final_author, final_text, final_state)."""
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

    updated_session = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session.id,
    )
    final_state = dict(updated_session.state) if updated_session else {}
    return final_author, final_text, final_state


async def evaluate_all() -> int:
    """Run all 5 test tickets, print their outputs, and return exit code (0 on full pass)."""
    session_service = InMemorySessionService()
    runner = Runner(
        app_name=APP_NAME,
        agent=root_agent,
        session_service=session_service,
    )

    failures = 0
    for category, ticket_text, expected_author in TEST_TICKETS:
        final_author, final_text, final_state = await run_ticket(
            runner=runner,
            session_service=session_service,
            ticket_text=ticket_text,
        )
        passed = final_author == expected_author
        if not passed:
            failures += 1

        status = "PASS" if passed else "FAIL"
        print(f"=== [{status}] Category: {category} ===")
        print(f"Ticket:          {ticket_text}")
        print(f"Expected Author: {expected_author}")
        print(f"Actual Author:   {final_author}")
        print(f"Escalated:       {final_state.get('escalated', False)}")
        print(f"Classification:  {final_state.get('classification')}")
        print(f"Final Output:\n{final_text}\n")

    print(f"Summary: {len(TEST_TICKETS) - failures}/{len(TEST_TICKETS)} tickets routed as expected.")
    return 1 if failures else 0


def main() -> None:
    """CLI entrypoint."""
    raise SystemExit(asyncio.run(evaluate_all()))


if __name__ == "__main__":
    main()
