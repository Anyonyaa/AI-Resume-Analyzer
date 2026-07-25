from sqlalchemy import Column, Integer, String, Text
from database import Base


class ResumeAnalysis(Base):
    __tablename__ = "resume_analysis"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String, nullable=False)

    ats_score = Column(Integer, nullable=False)

    skills = Column(Text, nullable=False)

    suggestions = Column(Text, nullable=False)