import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.email_agent import AIEmailAssistantAgent
from schemas.email_schemas import EmailDraftRequest

def main():
    print("==========================================================")
    print("   PROJECT 21 — AI EMAIL ASSISTANT AGENT DEMO ")
    print("==========================================================\n")

    agent = AIEmailAssistantAgent()
    req = EmailDraftRequest(
        recipient_name="David Miller",
        email_subject="Q4 Deployment Update",
        key_points=[
            "Completed microservices migration",
            "Staging QA deployment ready for review"
        ],
        tone="professional"
    )

    res = agent.draft_email(req)
    print(res.full_email)
    print("----------------------------------------------------------")

if __name__ == "__main__":
    main()
