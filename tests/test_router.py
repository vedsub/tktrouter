"""Unit tests for ticket_router.router."""

from google.adk.agents import Agent

from ticket_router.router import ticket_router
from ticket_router.specialists import SPECIALISTS


def test_router_configuration() -> None:
    """Verify ticket_router uses gemini-2.5-flash, {classification}, and SPECIALISTS sub-agents."""
    assert isinstance(ticket_router, Agent)
    assert ticket_router.name == "ticket_router"
    assert ticket_router.model == "gemini-2.5-flash"
    assert "{classification}" in ticket_router.instruction
    assert "security" in ticket_router.instruction
    assert "account_agent" in ticket_router.instruction


def test_router_sub_agents() -> None:
    """Verify ticket_router registers all four specialist sub-agents."""
    assert len(ticket_router.sub_agents) == 4
    assert [agent.name for agent in ticket_router.sub_agents] == [
        agent.name for agent in SPECIALISTS.values()
    ]
