"""Ticket router agent that dispatches classified tickets to specialists."""

from google.adk.agents import Agent
from google.genai import types

from .specialists import SPECIALISTS

ROUTER_INSTRUCTION = """You are a support ticket router.
Read the ticket classification from state:
{classification}

Do not answer the customer directly. Immediately transfer the conversation to the matching specialist sub-agent based on the classification `category`:
- `billing` -> `billing_agent`
- `technical` -> `technical_agent`
- `account` -> `account_agent`
- `general` -> `general_agent`
- `security` -> `account_agent`
"""

ticket_router = Agent(
    name="ticket_router",
    model="gemini-2.5-flash",
    description="Routes classified support tickets to the appropriate specialist sub-agent.",
    instruction=ROUTER_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
    sub_agents=list(SPECIALISTS.values()),
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
