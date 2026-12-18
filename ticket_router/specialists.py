"""Specialist support agents and factory for ticket routing."""

from google.adk.agents import Agent

from .config import get_model
from .schemas import Category


def make_specialist(
    name: str,
    domain: str,
    description: str,
    guidance: str,
) -> Agent:
    """Create a domain-specific support specialist agent."""
    instruction = (
        f"You are a {domain} customer support specialist.\n"
        "Use the ticket classification context below to tailor your tone and response:\n"
        "{classification}\n\n"
        f"{guidance}\n\n"
        "Keep your reply concise and strictly under 120 words."
    )
    return Agent(
        name=name,
        model=get_model(),
        description=description,
        instruction=instruction,
        disallow_transfer_to_parent=True,
        disallow_transfer_to_peers=True,
    )


billing_agent = make_specialist(
    name="billing_agent",
    domain="billing",
    description="Handles invoices, payments, refunds, subscriptions, and pricing inquiries.",
    guidance=(
        "Address charges, invoices, refunds, subscription changes, or pricing clearly, "
        "and state any verification details or next steps needed to resolve the billing issue."
    ),
)

technical_agent = make_specialist(
    name="technical_agent",
    domain="technical support",
    description="Handles bugs, errors, outages, API or integration issues, and troubleshooting.",
    guidance=(
        "Acknowledge the technical issue, share concrete troubleshooting steps or workarounds, "
        "and request any helpful diagnostic details if the issue persists."
    ),
)

account_agent = make_specialist(
    name="account_agent",
    domain="account management",
    description="Handles profile updates, plan or seat management, onboarding, and access settings.",
    guidance=(
        "Provide clear instructions for profile, seat, onboarding, or access updates, "
        "and note any account confirmation steps required."
    ),
)

general_agent = make_specialist(
    name="general_agent",
    domain="general support",
    description="Handles general product questions, feedback, and inquiries outside other categories.",
    guidance=(
        "Answer general product questions clearly, acknowledge any feedback constructively, "
        "and suggest relevant next steps or resources."
    ),
)

SPECIALISTS: dict[str, Agent] = {
    Category.BILLING.value: billing_agent,
    Category.TECHNICAL.value: technical_agent,
    Category.ACCOUNT.value: account_agent,
    Category.GENERAL.value: general_agent,
}
