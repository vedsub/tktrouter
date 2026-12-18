"""Ticket classifier agent definition."""

from google.adk.agents import Agent
from google.genai import types

from .config import get_model
from .schemas import TicketClassification

CLASSIFIER_INSTRUCTION = """You are a customer support ticket classifier.
Analyze the incoming ticket and classify it accurately according to the schema:

- category:
  - billing: invoices, charges, payments, refunds, subscriptions, pricing inquiries
  - technical: bugs, errors, outages, API/integration issues, troubleshooting
  - account: profile updates, plan or seat management, onboarding, access settings
  - general: general product questions, feedback, inquiries not fitting other categories
  - security: suspected breaches, unauthorized access, credential leaks, abuse, vulnerabilities
- priority: low, medium, high, or urgent based on business/user impact and urgency
- sentiment: positive, neutral, negative, or frustrated based on the customer's tone
- needs_human: true if the issue requires human review or escalation (always true for security issues or severe frustration/outages), otherwise false
- summary: a concise one-sentence summary of the customer's issue
"""

ticket_classifier = Agent(
    name="ticket_classifier",
    model=get_model(),
    description="Classifies incoming support tickets into structured routing metadata.",
    instruction=CLASSIFIER_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
    output_schema=TicketClassification,
    output_key="classification",
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)
