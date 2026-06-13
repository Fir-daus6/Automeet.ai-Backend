from typing import Union, TYPE_CHECKING

from sqlalchemy import Integer, String, ForeignKey, Boolean, JSON, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.database.base_class import Base
from app.models.base_mixins import BaseIDModelMixin


if TYPE_CHECKING:
    from app.models.users import User
else:
    User = "User"


class ActivityLog(BaseIDModelMixin, Base):
    """Activity log model."""

    __tablename__ = "activity_logs"

    # ✅ FIXED: use users.id (NOT uuid)
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    entity: Mapped[str] = mapped_column(String(50), nullable=False)

    previous_data: Mapped[Union[dict, list]] = mapped_column(
        JSON,
        nullable=True,
        default={}
    )

    new_data: Mapped[Union[dict, list]] = mapped_column(
        JSON,
        nullable=True,
        default={}
    )

    action: Mapped[str] = mapped_column(String(50), nullable=False)

    description: Mapped[str] = mapped_column(Text, nullable=True)

    delete_protection: Mapped[bool] = mapped_column(Boolean, default=True)

    # relationship
    user: Mapped["User"] = relationship(
        "User",
        back_populates="activity_logs"
    )

    def __str__(self) -> str:
        return (
            f"ActivityLog(id={self.id}, entity={self.entity}, "
            f"action={self.action}, user_id={self.user_id})"
        )