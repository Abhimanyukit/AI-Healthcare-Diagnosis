from pydantic import BaseModel, Field


class AssessmentRequest(BaseModel):
    name: str = Field(default="User", max_length=100)
    age: int | None = Field(default=None, ge=1, le=120)
    gender: str | None = Field(default=None, max_length=30)
    symptoms: str = Field(min_length=3, max_length=2000)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)