from typing import Optional, TYPE_CHECKING

from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base_class import Base
from app.models.base_mixins import BaseModelMixin

if TYPE_CHECKING:
    from app.models.users import User
else:
    User = "User"


class TeamRole(Base, BaseModelMixin):
    __tablename__ = "team_roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    role: Mapped[str] = mapped_column(String(50), nullable=False)

    status: Mapped[str] = mapped_column(String(50), default="active", nullable=False)

    user: Mapped["User"] = relationship(
        "User",
        back_populates="team_roles"
    )