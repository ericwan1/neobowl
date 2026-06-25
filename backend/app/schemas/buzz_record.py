from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.buzz_record import BuzzResult


class BuzzRecordBase(BaseModel):
    user_id: int | None = None
    question_id: int
    room_code: str
    word_index_at_buzz: int
    result: BuzzResult
    points: int


class BuzzRecordCreate(BuzzRecordBase):
    pass


class BuzzRecordUpdate(BaseModel):
    user_id: int | None = None
    question_id: int | None = None
    room_code: str | None = None
    word_index_at_buzz: int | None = None
    result: BuzzResult | None = None
    points: int | None = None


class BuzzRecordRead(BuzzRecordBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
