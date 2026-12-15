from datetime import datetime
from typing import Optional

from sqlalchemy import String, CheckConstraint, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from common.schemas import BaseSchema

class Message(BaseSchema):

    __tablename__ = "messages"
    __table_args__ = (
        CheckConstraint(
            sqltext="NOT (subject IS NULL AND body IS NULL)",
            name="MESSAGE_SUBJECT_OR_BODY_PRESENT"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    subject: Mapped[Optional[str]] = mapped_column(String(100), nullable=True, default=None)
    is_spam: Mapped[Optional[bool]] = mapped_column(nullable=True, default=None)
    body: Mapped[Optional[str]] = mapped_column(String(2_000), nullable=True, default=None)
    sent_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True, default=None)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True, default=None)
