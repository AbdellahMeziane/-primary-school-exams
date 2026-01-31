from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.exam import Exam, Question, UserProgress
from app.models.user import User
from app.auth import get_optional_user
from app.utils.exam_loader import load_exams_from_file, save_exams_to_file
from pydantic import BaseModel
import json
import os

router = APIRouter()

class QuestionResponse(BaseModel):
    id: int
    question_type: str
    question_text_ar: str
    options: Optional[dict] = None
    order: int

    class Config:
        from_attributes = True

class ExamResponse(BaseModel):
    id: int
    grade_level: int
    subject: str
    date: datetime
    title_ar: str
    description_ar: Optional[str] = None
    questions: List[QuestionResponse] = []

    class Config:
        from_attributes = True

class ExamListResponse(BaseModel):
    id: int
    grade_level: int
    subject: str
    date: datetime
    title_ar: str
    description_ar: Optional[str] = None

    class Config:
        from_attributes = True

class SubmitExamRequest(BaseModel):
    answers: dict  # {question_id: answer}

class SubmitExamResponse(BaseModel):
    score: int
    correct_answers: dict
    user_answers: dict

@router.get("/", response_model=List[ExamListResponse])
async def list_exams(
    grade_level: Optional[int] = None,
    subject: Optional[str] = None,
    date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """List available exams with optional filters"""
    query = db.query(Exam)
    
    if grade_level:
        query = query.filter(Exam.grade_level == grade_level)
    if subject:
        query = query.filter(Exam.subject == subject)
    if date:
        try:
            date_obj = datetime.fromisoformat(date)
            query = query.filter(Exam.date >= date_obj)
        except:
            pass
    
    exams = query.order_by(Exam.date.desc()).all()
    return exams

@router.get("/{exam_id}", response_model=ExamResponse)
async def get_exam(exam_id: int, db: Session = Depends(get_db)):
    """Get specific exam with questions"""
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    
    # Load questions ordered by order field
    questions = db.query(Question).filter(Question.exam_id == exam_id).order_by(Question.order).all()
    exam.questions = questions
    
    return exam

@router.post("/{exam_id}/submit", response_model=SubmitExamResponse)
async def submit_exam(
    exam_id: int,
    request: SubmitExamRequest,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Submit exam answers and get results"""
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    
    questions = db.query(Question).filter(Question.exam_id == exam_id).all()
    if not questions:
        raise HTTPException(status_code=404, detail="No questions found for this exam")
    
    # Calculate score
    correct_count = 0
    total_count = len(questions)
    correct_answers = {}
    user_answers = request.answers
    
    for question in questions:
        user_answer = user_answers.get(str(question.id))
        correct_answer = question.correct_answer
        
        correct_answers[str(question.id)] = correct_answer
        
        if user_answer == correct_answer:
            correct_count += 1
    
    score = int((correct_count / total_count) * 100) if total_count > 0 else 0
    
    # Save progress if user authenticated
    if current_user:
        progress = UserProgress(
            user_id=current_user.id,
            exam_id=exam_id,
            score=score,
            answers=user_answers
        )
        db.add(progress)
        db.commit()
    
    return SubmitExamResponse(
        score=score,
        correct_answers=correct_answers,
        user_answers=user_answers
    )

@router.post("/load-from-file")
async def load_exams_from_file_endpoint(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Load exams from uploaded JSON file"""
    try:
        contents = await file.read()
        data = json.loads(contents.decode('utf-8'))
        
        exams_data = data.get('exams', [])
        created_count = 0
        
        for exam_data in exams_data:
            # Check if exam already exists
            existing = db.query(Exam).filter(
                Exam.grade_level == exam_data.get('grade_level'),
                Exam.subject == exam_data.get('subject'),
                Exam.title_ar == exam_data.get('title_ar')
            ).first()
            
            if existing:
                continue
            
            # Create exam
            exam = Exam(
                grade_level=exam_data.get('grade_level'),
                subject=exam_data.get('subject'),
                date=datetime.fromisoformat(exam_data.get('date', datetime.utcnow().isoformat())),
                title_ar=exam_data.get('title_ar', ''),
                description_ar=exam_data.get('description_ar')
            )
            db.add(exam)
            db.flush()
            
            # Add questions
            for q_data in exam_data.get('questions', []):
                question = Question(
                    exam_id=exam.id,
                    question_type=q_data.get('question_type', 'multiple_choice'),
                    question_text_ar=q_data.get('question_text_ar', ''),
                    correct_answer=q_data.get('correct_answer', ''),
                    options=q_data.get('options'),
                    order=q_data.get('order', 0)
                )
                db.add(question)
            
            created_count += 1
        
        db.commit()
        
        return {"message": f"تم تحميل {created_count} امتحان بنجاح", "created": created_count}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"خطأ في تحميل الملف: {str(e)}")

@router.get("/load-from-local")
async def load_exams_from_local_file(
    file_path: str = "exams.json",
    db: Session = Depends(get_db)
):
    """Load exams from local JSON file"""
    try:
        exams_data = await load_exams_from_file(file_path)
        created_count = 0
        
        for exam_data in exams_data:
            existing = db.query(Exam).filter(
                Exam.grade_level == exam_data.get('grade_level'),
                Exam.subject == exam_data.get('subject'),
                Exam.title_ar == exam_data.get('title_ar')
            ).first()
            
            if existing:
                continue
            
            exam = Exam(
                grade_level=exam_data.get('grade_level'),
                subject=exam_data.get('subject'),
                date=datetime.fromisoformat(exam_data.get('date', datetime.utcnow().isoformat())),
                title_ar=exam_data.get('title_ar', ''),
                description_ar=exam_data.get('description_ar')
            )
            db.add(exam)
            db.flush()
            
            for q_data in exam_data.get('questions', []):
                question = Question(
                    exam_id=exam.id,
                    question_type=q_data.get('question_type', 'multiple_choice'),
                    question_text_ar=q_data.get('question_text_ar', ''),
                    correct_answer=q_data.get('correct_answer', ''),
                    options=q_data.get('options'),
                    order=q_data.get('order', 0)
                )
                db.add(question)
            
            created_count += 1
        
        db.commit()
        
        return {"message": f"تم تحميل {created_count} امتحان بنجاح", "created": created_count}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"خطأ في تحميل الملف: {str(e)}")
