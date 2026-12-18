"""Unit tests for ticket_router.schemas."""

import pytest
from pydantic import ValidationError

from ticket_router.schemas import (
    Category,
    Priority,
    Sentiment,
    TicketClassification,
)


def test_valid_ticket_classification() -> None:
    """Verify a valid TicketClassification instance parses and preserves fields."""
    ticket = TicketClassification(
        category=Category.BILLING,
        priority=Priority.HIGH,
        sentiment=Sentiment.NEGATIVE,
        needs_human=False,
        summary="Customer was charged twice for their monthly subscription.",
    )

    assert ticket.category is Category.BILLING
    assert ticket.priority is Priority.HIGH
    assert ticket.sentiment is Sentiment.NEGATIVE
    assert ticket.needs_human is False
    assert ticket.summary == "Customer was charged twice for their monthly subscription."


def test_invalid_category_raises_validation_error() -> None:
    """Verify an unrecognized ticket category raises ValidationError."""
    with pytest.raises(ValidationError):
        TicketClassification(
            category="shipping",
            priority=Priority.MEDIUM,
            sentiment=Sentiment.NEUTRAL,
            needs_human=False,
            summary="Where is my physical package?",
        )
