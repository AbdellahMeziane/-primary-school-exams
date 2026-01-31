from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    grade_level = Column(Integer, nullable=False)  # 1-5
    subject = Column(String, nullable=False)  # arabic, math, french, science, islamic, social
    date = Column(DateTime(timezone=True), nullable=False)
    title_ar = Column(String, nullable=False)
    description_ar = Column(Text, nullable=True)
    source_api_url = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    questions = relationship("Question", back_populates="exam", cascade="all, delete-orphan")
    progress = relationship("UserProgress", back_populates="exam")

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    question_type = Column(String, nullable=False)  # multiple_choice, fill_blank, true_false
    question_text_ar = Column(Text, nullable=False)
    correct_answer = Column(String, nullable=False)
    options = Column(JSON, nullable=True)  # For multiple choice options
    order = Column(Integer, default=0)

    # Relationships
    exam = relationship("Exam", back_populates="questions")

class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    score = Column(Integer, nullable=False)  # Percentage
    answers = Column(JSON, nullable=False)  # Store user's answers
    completed_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="progress")
    exam = relationship("Exam", back_populates="progress")
