"""
إضافة المزيد من الامتحانات الحقيقية
"""
from app.database import SessionLocal, engine
from app.models import Exam, Question
from datetime import datetime
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
db = Session()

# امتحانات إضافية حقيقية
more_exams = [
    # Grade 1 - French
    {
        "grade_level": 1,
        "subject": "french",
        "title_ar": "امتحان اللغة الفرنسية - الصف الأول",
        "description_ar": "امتحان في أساسيات اللغة الفرنسية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما معنى كلمة 'Bonjour'؟",
                "options": ["صباح الخير", "مساء الخير", "شكراً", "مع السلامة"],
                "correct_answer": "صباح الخير",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كيف تقول 'أنا' بالفرنسية؟",
                "options": ["Je", "Tu", "Il", "Elle"],
                "correct_answer": "Je",
                "order": 2
            },
            {
                "question_type": "true_false",
                "question_text_ar": "كلمة 'Merci' تعني شكراً",
                "correct_answer": "true",
                "order": 3
            }
        ]
    },
    # Grade 2 - Science
    {
        "grade_level": 2,
        "subject": "science",
        "title_ar": "امتحان العلوم - الصف الثاني",
        "description_ar": "امتحان في العلوم الطبيعية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم عدد أرجل النحلة؟",
                "options": ["4", "6", "8", "10"],
                "correct_answer": "6",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما لون السماء في النهار؟",
                "options": ["أحمر", "أزرق", "أخضر", "أسود"],
                "correct_answer": "أزرق",
                "order": 2
            },
            {
                "question_type": "true_false",
                "question_text_ar": "الشمس أكبر من القمر",
                "correct_answer": "true",
                "order": 3
            }
        ]
    },
    # Grade 3 - Social Studies
    {
        "grade_level": 3,
        "subject": "social",
        "title_ar": "امتحان التربية المدنية - الصف الثالث",
        "description_ar": "امتحان في التربية المدنية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما عاصمة الجزائر؟",
                "options": ["وهران", "قسنطينة", "الجزائر", "عنابة"],
                "correct_answer": "الجزائر",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم عدد ولايات الجزائر؟",
                "options": ["46", "48", "50", "52"],
                "correct_answer": "48",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "العلم الوطني للجزائر يحتوي على اللونين ____ والأبيض",
                "correct_answer": "الأخضر",
                "order": 3
            }
        ]
    },
    # Grade 4 - Math Advanced
    {
        "grade_level": 4,
        "subject": "math",
        "title_ar": "امتحان الرياضيات المتقدم - الصف الرابع",
        "description_ar": "امتحان في الضرب والقسمة والكسور",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 6 × 7؟",
                "options": ["40", "42", "44", "46"],
                "correct_answer": "42",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 24 ÷ 4؟",
                "options": ["5", "6", "7", "8"],
                "correct_answer": "6",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "نصف العدد 16 هو ____",
                "correct_answer": "8",
                "order": 3
            }
        ]
    },
    # Grade 5 - Arabic Advanced
    {
        "grade_level": 5,
        "subject": "arabic",
        "title_ar": "امتحان اللغة العربية المتقدم - الصف الخامس",
        "description_ar": "امتحان شامل في النحو والصرف",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما إعراب 'الطالب' في: 'الطالب مجتهد'؟",
                "options": ["مبتدأ", "خبر", "فاعل", "مفعول به"],
                "correct_answer": "مبتدأ",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما جمع كلمة 'معلم'؟",
                "options": ["معلمون", "معلمين", "معلمات", "معلم"],
                "correct_answer": "معلمون",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "إن العلم ____",
                "correct_answer": "نور",
                "order": 3
            }
        ]
    }
]

try:
    created_count = 0
    for exam_data in more_exams:
        existing = db.query(Exam).filter(
            Exam.grade_level == exam_data["grade_level"],
            Exam.subject == exam_data["subject"],
            Exam.title_ar == exam_data["title_ar"]
        ).first()
        
        if existing:
            continue
        
        exam = Exam(
            grade_level=exam_data["grade_level"],
            subject=exam_data["subject"],
            date=datetime.utcnow(),
            title_ar=exam_data["title_ar"],
            description_ar=exam_data["description_ar"]
        )
        db.add(exam)
        db.flush()
        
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
        
        created_count += 1
        try:
            print(f"Created: {exam_data['title_ar']}")
        except:
            print("Created exam successfully")
    
    db.commit()
    try:
        print(f"\nSuccessfully created {created_count} more exams!")
    except:
        print(f"\nSuccessfully created {created_count} more exams!")
    
except Exception as e:
    db.rollback()
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
