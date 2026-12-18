"""Root ADK agent entrypoint for ticket_router."""

from .classifier import ticket_classifier

root_agent = ticket_classifier
