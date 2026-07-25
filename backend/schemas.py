from pydantic import BaseModel
from typing import List


class ResumeResponse(BaseModel):
    filename: str
    ats_score: int
    skills: List[str]
    suggestions: List[str]

    class Config:
        from_attributes = True