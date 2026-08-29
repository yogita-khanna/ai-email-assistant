import pytest
from core.email_agent import AIEmailAssistantAgent
from schemas.email_schemas import EmailDraftRequest

def test_email_drafting():
    agent = AIEmailAssistantAgent()
    req = EmailDraftRequest(
        recipient_name="Sarah",
        email_subject="Sprint Planning",
        key_points=["Review ticket backlog", "Set sprint velocity goals"],
        tone="professional"
    )
    res = agent.draft_email(req)

    assert "Sarah" in res.salutation
    assert "Sprint Planning" in res.full_email
