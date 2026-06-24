import enum
from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin

if TYPE_CHECKING:
    from app.models.question import Question
    from app.models.user import User


class BuzzResult(str, enum.Enum):
    CORRECT = "correct"
    INCORRECT = "incorrect"
    NO_BUZZ = "no_buzz"


class BuzzRecord(Base, TimestampMixin):
    __tablename__ = "buzz_records"
    __table_args__ = (Index("ix_buzz_records_user_id", "user_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    question_id: Mapped[int] = mapped_column(
        ForeignKey("questions.id", ondelete="CASCADE"),
        nullable=False,
    )
    room_code: Mapped[str] = mapped_column(String(16), nullable=False)
    word_index_at_buzz: Mapped[int] = mapped_column(Integer, nullable=False)
    result: Mapped[BuzzResult] = mapped_column(
        SAEnum(
            BuzzResult,
            name="buzz_result",
            values_callable=lambda enum_cls: [member.value for member in enum_cls],
            create_type=False,
        ),
        nullable=False,
    )
    points: Mapped[int] = mapped_column(Integer, nullable=False)

    user: Mapped["User | None"] = relationship(back_populates="buzz_records")
    question: Mapped["Question"] = relationship(back_populates="buzz_records")
