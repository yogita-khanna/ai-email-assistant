from schemas.email_schemas import EmailDraftRequest, EmailDraftResponse

class AIEmailAssistantAgent:
    """
    AI Agent for drafting smart emails, replies, and tone customization.
    """
    def draft_email(self, req: EmailDraftRequest) -> EmailDraftResponse:
        salutation = f"Hi {req.recipient_name}," if req.tone == "casual" else f"Dear {req.recipient_name},"
        sign_off = "Best regards,\nEngineering Team"

        pts = "\n".join(f"- {p}" for p in req.key_points)
        body = f"Regarding '{req.email_subject}':\n\n{pts}\n\nPlease let me know your feedback."
        full_email = f"Subject: {req.email_subject}\n\n{salutation}\n\n{body}\n\n{sign_off}"

        return EmailDraftResponse(
            subject_line=req.email_subject,
            salutation=salutation,
            body=body,
            sign_off=sign_off,
            full_email=full_email
        )
