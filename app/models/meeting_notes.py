from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base_class import Base

if TYPE_CHECKING:
    from .meetings import Meetings


class MeetingNotes(Base):
    __tablename__ = "meeting_notes"

    id: Mapped[int] = mapped_column(primary_key=True)

    meeting_id: Mapped[int] = mapped_column(ForeignKey("meetings.id"), nullable=False)

    summary: Mapped[str] = mapped_column(Text, nullable=False)

    action_items: Mapped[str] = mapped_column(Text, nullable=True)

    meeting: Mapped["Meetings"] = relationship("Meetings",back_populates="notes")