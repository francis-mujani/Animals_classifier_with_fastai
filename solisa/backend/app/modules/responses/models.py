from datetime import datetime

from sqlalchemy import Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import ResponseStatus
from app.db.base import Base, TimestampMixin, UTCDateTime, new_uuid, utcnow


class Response(TimestampMixin, Base):
    __tablename__ = "responses"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    question_id: Mapped[str] = mapped_column(String(36), ForeignKey("questions.id"))
    author_user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"))
    institution_name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    content: Mapped[str] = mapped_column(Text)
    status: Mapped[ResponseStatus] = mapped_column(
        Enum(ResponseStatus, native_enum=False, length=20), default=ResponseStatus.DRAFT
    )
    published_at: Mapped[datetime | None] = mapped_column(UTCDateTime, nullable=True)


class ResponseRevision(Base):
    __tablename__ = "response_revisions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    response_id: Mapped[str] = mapped_column(String(36), ForeignKey("responses.id"))
    content: Mapped[str] = mapped_column(Text)
    edited_by_user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(UTCDateTime, default=utcnow)
