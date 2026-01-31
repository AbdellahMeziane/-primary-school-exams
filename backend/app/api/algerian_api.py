from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
import httpx
from bs4 import BeautifulSoup
from app.database import get_db
from app.models.exam import Exam, Question
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()
ALGERIAN_API_BASE_URL = os.getenv("ALGERIAN_API_BASE_URL", "")

async def fetch_exams_from_api(grade_level: int, subject: str, date: Optional[str] = None):
    """
    Fetch exams from Algerian education API
    This is a placeholder - actual implementation depends on the API structure
    """
    if not ALGERIAN_API_BASE_URL:
        # Return mock data for development
        return {
            "exams": [
                {
                    "title_ar": f"امتحان {subject} للصف {grade_level}",
                    "description_ar": f"امتحان تجريبي في مادة {subject}",
                    "questions": [
                        {
                            "question_type": "multiple_choice",
                            "question_text_ar": "ما هي عاصمة الجزائر؟",
                            "options": ["الجزائر", "وهران", "قسنطينة", "عنابة"],
                            "correct_answer": "الجزائر",
                            "order": 1
                        }
                    ]
                }
            ]
        }
    
    try:
        async with httpx.AsyncClient() as client:
            params = {
                "grade": grade_level,
                "subject": subject
            }
            if date:
                params["date"] = date
            
            response = await client.get(f"{ALGERIAN_API_BASE_URL}/exams", params=params)
            response.raise_for_status()
            return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching from API: {str(e)}")

async def parse_exam_data(exam_data: dict, grade_level: int, subject: str, date: datetime):
    """Parse exam data from API and create Exam/Question objects"""
    exam = Exam(
        grade_level=grade_level,
        subject=subject,
        date=date,
        title_ar=exam_data.get("title_ar", ""),
        description_ar=exam_data.get("description_ar"),
        source_api_url=ALGERIAN_API_BASE_URL
    )
    
    questions = []
    for q_data in exam_data.get("questions", []):
        question = Question(
            question_type=q_data.get("question_type", "multiple_choice"),
            question_text_ar=q_data.get("question_text_ar", ""),
            correct_answer=q_data.get("correct_answer", ""),
            options=q_data.get("options"),
            order=q_data.get("order", 0)
        )
        questions.append(question)
    
    return exam, questions

@router.get("/sync")
async def sync_exams(
    grade_level: Optional[int] = None,
    subject: Optional[str] = None,
    date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Sync exams from Algerian education API"""
    if not grade_level or not subject:
        raise HTTPException(status_code=400, detail="grade_level and subject are required")
    
    # Fetch from API
    api_data = await fetch_exams_from_api(grade_level, subject, date)
    
    exam_date = datetime.fromisoformat(date) if date else datetime.utcnow()
    
    synced_count = 0
    for exam_data in api_data.get("exams", []):
        # Check if exam already exists
        existing = db.query(Exam).filter(
            Exam.grade_level == grade_level,
            Exam.subject == subject,
            Exam.date == exam_date,
            Exam.title_ar == exam_data.get("title_ar")
        ).first()
        
        if existing:
            continue
        
        # Create exam and questions
        exam, questions = await parse_exam_data(exam_data, grade_level, subject, exam_date)
        db.add(exam)
        db.flush()  # Get exam ID
        
        for question in questions:
            question.exam_id = exam.id
            db.add(question)
        
        synced_count += 1
    
    db.commit()
    
    return {"message": f"Synced {synced_count} exams", "synced_count": synced_count}
