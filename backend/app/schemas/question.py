from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.answer_parsed import AnswerParsed


class QuestionBase(BaseModel):
    text: str
    answer: str
    answer_parsed: AnswerParsed
    category: str
    subcategory: str | None = None
    difficulty: str
    power_mark_index: int | None = None
    source: str | None = None
    packet: str | None = None


class QuestionCreate(QuestionBase):
    pass


class QuestionUpdate(BaseModel):
    text: str | None = None
    answer: str | None = None
    answer_parsed: AnswerParsed | None = None
    category: str | None = None
    subcategory: str | None = None
    difficulty: str | None = None
    power_mark_index: int | None = None
    source: str | None = None
    packet: str | None = None


class QuestionRead(QuestionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
