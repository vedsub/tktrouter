"""Unit tests for ticket_router.router."""

from types import SimpleNamespace

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.genai import types

from ticket_router.config import DEFAULT_MODEL_NAME
from ticket_router.router import security_fast_path, ticket_router
from ticket_router.specialists import SPECIALISTS


def test_router_configuration() -> None:
    """Verify ticket_router uses LiteLlm OpenAI model, {classification}, and security_fast_path."""
    assert isinstance(ticket_router, Agent)
    assert ticket_router.name == "ticket_router"
    assert isinstance(ticket_router.model, LiteLlm)
    assert ticket_router.model.model == DEFAULT_MODEL_NAME
    assert "{classification}" in ticket_router.instruction
    assert "security" not in ticket_router.instruction
    assert "account_agent" in ticket_router.instruction
    assert ticket_router.before_agent_callback is security_fast_path


def test_router_sub_agents() -> None:
    """Verify ticket_router registers all four specialist sub-agents."""
    assert len(ticket_router.sub_agents) == 4
    assert [agent.name for agent in ticket_router.sub_agents] == [
        agent.name for agent in SPECIALISTS.values()
    ]


def test_security_fast_path_escalates_security_dict() -> None:
    """Verify security_fast_path sets escalated=True and returns Content for security dict."""
    ctx = SimpleNamespace(state={"classification": {"category": "security"}})
    result = security_fast_path(ctx)  # type: ignore[arg-type]
    assert ctx.state["escalated"] is True
    assert isinstance(result, types.Content)
    assert result.parts and "escalated" in (result.parts[0].text or "").lower()


def test_security_fast_path_escalates_security_json_string() -> None:
    """Verify security_fast_path handles JSON-encoded classification state."""
    ctx = SimpleNamespace(state={"classification": '{"category": "security", "priority": "urgent"}'})
    result = security_fast_path(ctx)  # type: ignore[arg-type]
    assert ctx.state["escalated"] is True
    assert isinstance(result, types.Content)


def test_security_fast_path_skips_non_security() -> None:
    """Verify security_fast_path returns None for non-security categories."""
    ctx = SimpleNamespace(state={"classification": {"category": "billing"}})
    result = security_fast_path(ctx)  # type: ignore[arg-type]
    assert result is None
    assert "escalated" not in ctx.state


def test_security_fast_path_skips_missing_classification() -> None:
    """Verify security_fast_path returns None when classification is missing."""
    ctx = SimpleNamespace(state={})
    assert security_fast_path(ctx) is None  # type: ignore[arg-type]
