from typing import Optional, TYPE_CHECKING, Literal

from sqlalchemy import DateTime, Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base_class import Base
from app.models.base_mixins import BaseModelMixin

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.activity_logs import ActivityLog
    from app.models.meeting_transcripts import MeetingTranscript
    from app.models.meeting_notes import MeetingNotes



Meetingduration = Literal["30 minutes", "1 hour", "1.5 hours", "2 hours"]
Meetingplatform = Literal["Zoom", "Google Meet", "Microsoft Teams", "Slack Huddle"]
MeetingStatus = Literal["scheduled", "in_progress", "completed", "cancelled"]


class Meetings(Base, BaseModelMixin):
    __tablename__ = "meetings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    date: Mapped[DateTime] = mapped_column(DateTime, nullable=False)
    duration: Mapped[Meetingduration] = mapped_column(String(255), nullable=False)
    platform: Mapped[Meetingplatform] = mapped_column(String(255), nullable=False)
    participants: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[MeetingStatus] = mapped_column(String(255), nullable=False)
    created_by_id: Mapped[str] = mapped_column(ForeignKey("users.id"),nullable=False)
    scheduled_at: Mapped[DateTime] = mapped_column(DateTime, nullable=False)

    # relationships
    created_by: Mapped["User"] = relationship("User", back_populates="meetings")
    transcripts: Mapped[list["MeetingTranscript"]] = relationship(
        "MeetingTranscript", back_populates="meeting", cascade="all, delete-orphan"
    )
    notes: Mapped[list["MeetingNotes"]] = relationship(
        "MeetingNotes", back_populates="meeting", cascade="all, delete-orphan"
    )