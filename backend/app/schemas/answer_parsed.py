from pydantic import BaseModel, ConfigDict, Field


class AnswerParsed(BaseModel):
    accept: list[str] = Field(default_factory=list)
    prompt: list[str] = Field(default_factory=list)
    reject: list[str] = Field(default_factory=list)
