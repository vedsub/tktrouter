"""Root ADK agent entrypoint for ticket_router."""

from google.adk.agents import SequentialAgent

from .classifier import ticket_classifier
from .router import ticket_router

root_agent = SequentialAgent(
    name="ticket_pipeline",
    description="Classifies incoming support tickets and routes them to the appropriate specialist.",
    sub_agents=[ticket_classifier, ticket_router],
)
