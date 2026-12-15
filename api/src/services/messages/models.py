from datetime import datetime
from typing import Optional, Self, Literal

from pydantic import BaseModel, model_validator

class MessageCreate(BaseModel):
    """pydantic model for creating an email message"""
    subject: Optional[str] = None
    body: Optional[str] = None
    is_spam: Optional[bool] = None

    @model_validator(mode="after")
    def validate_message_or_body_not_none(self) -> Self:
        if self.subject is None and self.body is None:
            raise ValueError("'subject' or 'body' must be present")
        return self

class MessageRetrieve(MessageCreate):
    """pydantic model for retrieving an email message"""
    id: int
    sent_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
