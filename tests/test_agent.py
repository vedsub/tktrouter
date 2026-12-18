"""Unit tests for ticket_router.agent."""

from google.adk.agents import SequentialAgent

from ticket_router.agent import root_agent
from ticket_router.classifier import ticket_classifier
from ticket_router.router import ticket_router


def test_root_agent_is_ticket_pipeline() -> None:
    """Verify root_agent is a SequentialAgent orchestrating classifier then router."""
    assert isinstance(root_agent, SequentialAgent)
    assert root_agent.name == "ticket_pipeline"
    assert root_agent.sub_agents == [ticket_classifier, ticket_router]
