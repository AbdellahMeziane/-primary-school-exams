"""
Seed script to populate database with sample exam data
Run this script to add sample exams for testing
"""
from app.database import SessionLocal, engine
from app.models import Exam, Question, User, Gamification
from datetime import datetime
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
db = Session()

# Sample exams data
sample_exams = [
    {
        "grade_level": 1,
        "subject": "arabic",
        "title_ar": "امتحان اللغة العربية - الصف الأول",
        "description_ar": "امتحان تجريبي في اللغة العربية للصف الأول",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما هي أول حرف في الأبجدية العربية؟",
                "options": ["أ", "ب", "ت", "ث"],
                "correct_answer": "أ",
                "order": 1
            },
            {
                "question_type": "true_false",
                "question_text_ar": "حرف الألف هو أول حرف في الأبجدية",
                "correct_answer": "true",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "اكمل: أ_ب_ت",
                "correct_answer": "أ ب ت",
                "order": 3
            }
        ]
    },
    {
        "grade_level": 1,
        "subject": "math",
        "title_ar": "امتحان الرياضيات - الصف الأول",
        "description_ar": "امتحان تجريبي في الرياضيات للصف الأول",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 2 + 3؟",
                "options": ["4", "5", "6", "7"],
                "correct_answer": "5",
                "order": 1
            },
            {
                "question_type": "true_false",
                "question_text_ar": "5 + 5 = 10",
                "correct_answer": "true",
                "order": 2
            }
        ]
    },
    {
        "grade_level": 2,
        "subject": "arabic",
        "title_ar": "امتحان اللغة العربية - الصف الثاني",
        "description_ar": "امتحان تجريبي في اللغة العربية للصف الثاني",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما معنى كلمة 'مدرسة'؟",
                "options": ["بيت", "مدرسة", "سيارة", "كتاب"],
                "correct_answer": "مدرسة",
                "order": 1
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "الطالب يذهب إلى ال____",
                "correct_answer": "مدرسة",
                "order": 2
            }
        ]
    }
]

try:
    # Create sample exams
    for exam_data in sample_exams:
        # Check if exam already exists
        existing = db.query(Exam).filter(
            Exam.grade_level == exam_data["grade_level"],
            Exam.subject == exam_data["subject"],
            Exam.title_ar == exam_data["title_ar"]
        ).first()
        
        if existing:
            print(f"Exam already exists: {exam_data['title_ar']}")
            continue
        
        exam = Exam(
            grade_level=exam_data["grade_level"],
            subject=exam_data["subject"],
            date=datetime.utcnow(),
            title_ar=exam_data["title_ar"],
            description_ar=exam_data["description_ar"]
        )
        db.add(exam)
        db.flush()  # Get exam ID
        
        # Add questions
        for q_data in exam_data["questions"]:
            question = Question(
                exam_id=exam.id,
                question_type=q_data["question_type"],
                question_text_ar=q_data["question_text_ar"],
                correct_answer=q_data["correct_answer"],
                options=q_data.get("options"),
                order=q_data["order"]
            )
            db.add(question)
        
        print(f"Created exam: {exam_data['title_ar']}")
    
    db.commit()
    print("Sample data seeded successfully!")
    
except Exception as e:
    db.rollback()
    print(f"Error seeding data: {e}")
finally:
    db.close()
