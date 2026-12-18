"""Ticket router agent that dispatches classified tickets to specialists."""

import json

from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.genai import types

from .config import get_model
from .specialists import SPECIALISTS

ROUTER_INSTRUCTION = """You are a support ticket router.
Read the ticket classification from state:
{classification}

Do not answer the customer directly. Immediately transfer the conversation to the matching specialist sub-agent based on the classification `category`:
- `billing` -> `billing_agent`
- `technical` -> `technical_agent`
- `account` -> `account_agent`
- `general` -> `general_agent`
"""


def security_fast_path(callback_context: CallbackContext) -> types.Content | None:
    """Short-circuit the router when a ticket is classified as security."""
    classification = callback_context.state.get("classification")
    if classification is None:
        return None

    if isinstance(classification, str):
        try:
            classification = json.loads(classification)
        except json.JSONDecodeError:
            return None

    if isinstance(classification, dict):
        category = classification.get("category")
    else:
        category = getattr(classification, "category", None)

    if category == "security":
        callback_context.state["escalated"] = True
        return types.Content(
            role="model",
            parts=[
                types.Part(
                    text=(
                        "Your ticket has been flagged as a security issue and "
                        "immediately escalated to our security response team for urgent review."
                    )
                )
            ],
        )
    return None


ticket_router = Agent(
    name="ticket_router",
    model=get_model(),
    description="Routes classified support tickets to the appropriate specialist sub-agent.",
    instruction=ROUTER_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
    sub_agents=list(SPECIALISTS.values()),
    before_agent_callback=security_fast_path,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
