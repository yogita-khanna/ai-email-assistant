from typing import List
from pydantic import BaseModel, Field

class EmailDraftRequest(BaseModel):
    recipient_name: str
    email_subject: str
    key_points: List[str] = Field(min_length=1)
    tone: str = "professional"

class EmailDraftResponse(BaseModel):
    subject_line: str
    salutation: str
    body: str
    sign_off: str
    full_email: str
