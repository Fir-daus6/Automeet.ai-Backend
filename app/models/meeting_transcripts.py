from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Text, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base_class import Base

if TYPE_CHECKING:
    from .meetings import Meetings


class MeetingTranscript(Base):
    __tablename__ = "meeting_transcripts"

    id: Mapped[int] = mapped_column(primary_key=True)
    meeting_id: Mapped[int] = mapped_column(ForeignKey("meetings.id"))

    transcript_text: Mapped[str] = mapped_column(Text)
    language: Mapped[str] = mapped_column(String(50))

    meeting: Mapped["Meetings"] = relationship("Meetings", back_populates="transcripts")