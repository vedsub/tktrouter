# Ticket Routing Architecture (`p06_ticket_router`)

This document defines the ticket classification categories and routing pipeline used by `ticket_router`.

## Pipeline Flow

```text
classifier -> state['classification'] -> router -> specialist
```

1. **Classifier**: Evaluates the incoming support ticket and writes the structured classification result to `state['classification']`.
2. **Router**: Reads `state['classification']` and dispatches the ticket to the appropriate downstream handler based on its category.
3. **Specialist / Deterministic Handler**:
   - Standard categories (`billing`, `technical`, `account`, `general`) are routed to their dedicated LLM specialist agent (`gemini-2.5-flash`).
   - High-risk `security` tickets are handled by a **deterministic callback (no LLM)** to ensure predictable, policy-compliant escalation without model invocation.

## Ticket Categories

| Category | Target Handler | Execution Mode | Scope |
| :--- | :--- | :--- | :--- |
| `billing` | `billing_agent` | LLM (`gemini-2.5-flash`) | Invoices, payments, refunds, subscriptions, and pricing inquiries. |
| `technical` | `technical_agent` | LLM (`gemini-2.5-flash`) | Bugs, errors, outages, API/integration issues, and troubleshooting. |
| `account` | `account_agent` | LLM (`gemini-2.5-flash`) | Profile updates, plan/seat management, onboarding, and access settings. |
| `general` | `general_agent` | LLM (`gemini-2.5-flash`) | General product questions, feedback, and inquiries that do not fit other categories. |
| `security` | Deterministic callback | Callback (**no LLM**) | Suspected breaches, unauthorized access, credential leaks, abuse, or vulnerability reports. |
