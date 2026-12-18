"""Unit tests for ticket_router.specialists."""

from google.adk.agents import Agent

from ticket_router.schemas import Category
from ticket_router.specialists import (
    SPECIALISTS,
    account_agent,
    billing_agent,
    general_agent,
    make_specialist,
    technical_agent,
)


def test_specialists_mapping() -> None:
    """Verify SPECIALISTS exports all four expected category-to-agent mappings."""
    assert SPECIALISTS == {
        Category.BILLING.value: billing_agent,
        Category.TECHNICAL.value: technical_agent,
        Category.ACCOUNT.value: account_agent,
        Category.GENERAL.value: general_agent,
    }
    assert Category.SECURITY.value not in SPECIALISTS


def test_specialist_configuration() -> None:
    """Verify each specialist uses gemini-2.5-flash, {classification}, and <120 words guidance."""
    expected_names = {
        "billing": "billing_agent",
        "technical": "technical_agent",
        "account": "account_agent",
        "general": "general_agent",
    }
    for key, expected_name in expected_names.items():
        agent = SPECIALISTS[key]
        assert isinstance(agent, Agent)
        assert agent.name == expected_name
        assert agent.model == "gemini-2.5-flash"
        assert "{classification}" in agent.instruction
        assert "120 words" in agent.instruction


def test_make_specialist_factory() -> None:
    """Verify make_specialist builds an Agent with expected defaults and instruction."""
    custom = make_specialist(
        name="custom_agent",
        domain="custom",
        description="Handles custom inquiries.",
        guidance="Provide custom help.",
    )
    assert isinstance(custom, Agent)
    assert custom.name == "custom_agent"
    assert custom.model == "gemini-2.5-flash"
    assert "{classification}" in custom.instruction
    assert "120 words" in custom.instruction
