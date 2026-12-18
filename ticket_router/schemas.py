"""Pydantic schemas and enums for ticket classification."""

from enum import Enum

from pydantic import BaseModel, Field


class Category(str, Enum):
    """Supported support ticket routing categories."""

    BILLING = "billing"
    TECHNICAL = "technical"
    ACCOUNT = "account"
    GENERAL = "general"
    SECURITY = "security"


class Priority(str, Enum):
    """Support ticket urgency levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Sentiment(str, Enum):
    """Detected customer sentiment in a support ticket."""

    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    FRUSTRATED = "frustrated"


class TicketClassification(BaseModel):
    """Structured output produced by the ticket classifier agent."""

    category: Category = Field(
        ...,
        description="Primary routing category for the ticket.",
    )
    priority: Priority = Field(
        ...,
        description="Urgency level of the ticket.",
    )
    sentiment: Sentiment = Field(
        ...,
        description="Detected customer sentiment.",
    )
    needs_human: bool = Field(
        ...,
        description="Whether the ticket requires human escalation.",
    )
    summary: str = Field(
        ...,
        min_length=1,
        description="Concise summary of the ticket.",
    )
