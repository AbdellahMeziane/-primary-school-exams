"""
Seed script with real exam and lesson data for Algerian primary schools
"""
from app.database import SessionLocal, engine
from app.models import Exam, Question
from datetime import datetime
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
db = Session()

# Real exam data for all grades
real_exams = [
    # Grade 1 - Arabic
    {
        "grade_level": 1,
        "subject": "arabic",
        "title_ar": "امتحان الفصل الأول - اللغة العربية",
        "description_ar": "امتحان شامل في القراءة والكتابة للصف الأول",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما هو الحرف الأول في كلمة 'أم'؟",
                "options": ["أ", "ب", "ت", "م"],
                "correct_answer": "أ",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم عدد حروف الأبجدية العربية؟",
                "options": ["26", "28", "30", "32"],
                "correct_answer": "28",
                "order": 2
            },
            {
                "question_type": "true_false",
                "question_text_ar": "حرف الباء يأتي بعد حرف الألف",
                "correct_answer": "true",
                "order": 3
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "أنا أقرأ في ال____",
                "correct_answer": "كتاب",
                "order": 4
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما معنى كلمة 'قلم'؟",
                "options": ["أداة للكتابة", "أداة للأكل", "أداة للرسم", "أداة للقراءة"],
                "correct_answer": "أداة للكتابة",
                "order": 5
            }
        ]
    },
    # Grade 1 - Math
    {
        "grade_level": 1,
        "subject": "math",
        "title_ar": "امتحان الفصل الأول - الرياضيات",
        "description_ar": "امتحان في الأعداد والعمليات الحسابية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما العدد الذي يأتي بعد 5؟",
                "options": ["4", "5", "6", "7"],
                "correct_answer": "6",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 3 + 2؟",
                "options": ["4", "5", "6", "7"],
                "correct_answer": "5",
                "order": 2
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 5 - 2؟",
                "options": ["2", "3", "4", "5"],
                "correct_answer": "3",
                "order": 3
            },
            {
                "question_type": "true_false",
                "question_text_ar": "4 + 4 = 8",
                "correct_answer": "true",
                "order": 4
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "10 - 5 = ____",
                "correct_answer": "5",
                "order": 5
            }
        ]
    },
    # Grade 2 - Arabic
    {
        "grade_level": 2,
        "subject": "arabic",
        "title_ar": "امتحان الفصل الثاني - اللغة العربية",
        "description_ar": "امتحان في القراءة والفهم والكتابة",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما نوع الجملة: 'الطالب يقرأ الكتاب'؟",
                "options": ["جملة فعلية", "جملة اسمية", "جملة استفهامية", "جملة تعجبية"],
                "correct_answer": "جملة فعلية",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما الفعل في الجملة: 'القطة تأكل السمك'؟",
                "options": ["القطة", "تأكل", "السمك", "لا يوجد"],
                "correct_answer": "تأكل",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "الطالب ____ إلى المدرسة كل يوم",
                "correct_answer": "يذهب",
                "order": 3
            },
            {
                "question_type": "true_false",
                "question_text_ar": "كلمة 'مدرسة' مؤنثة",
                "correct_answer": "true",
                "order": 4
            }
        ]
    },
    # Grade 2 - Math
    {
        "grade_level": 2,
        "subject": "math",
        "title_ar": "امتحان الفصل الثاني - الرياضيات",
        "description_ar": "امتحان في الجمع والطرح والأعداد",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 7 + 8؟",
                "options": ["14", "15", "16", "17"],
                "correct_answer": "15",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 12 - 5؟",
                "options": ["6", "7", "8", "9"],
                "correct_answer": "7",
                "order": 2
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما العدد الذي يأتي قبل 20؟",
                "options": ["18", "19", "21", "22"],
                "correct_answer": "19",
                "order": 3
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "5 + 5 + 5 = ____",
                "correct_answer": "15",
                "order": 4
            }
        ]
    },
    # Grade 3 - Arabic
    {
        "grade_level": 3,
        "subject": "arabic",
        "title_ar": "امتحان الفصل الأول - اللغة العربية",
        "description_ar": "امتحان في النحو والصرف والإملاء",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما إعراب كلمة 'الطالب' في: 'الطالب مجتهد'؟",
                "options": ["مبتدأ", "خبر", "فاعل", "مفعول"],
                "correct_answer": "مبتدأ",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما جمع كلمة 'طالب'؟",
                "options": ["طالبون", "طلاب", "طالبات", "طلبة"],
                "correct_answer": "طلاب",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "الكتاب ____ على الطاولة",
                "correct_answer": "موجود",
                "order": 3
            }
        ]
    },
    # Grade 3 - Math
    {
        "grade_level": 3,
        "subject": "math",
        "title_ar": "امتحان الفصل الأول - الرياضيات",
        "description_ar": "امتحان في الضرب والقسمة",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 3 × 4؟",
                "options": ["10", "12", "14", "16"],
                "correct_answer": "12",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 15 ÷ 3؟",
                "options": ["3", "4", "5", "6"],
                "correct_answer": "5",
                "order": 2
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "2 × 5 = ____",
                "correct_answer": "10",
                "order": 3
            }
        ]
    },
    # Grade 4 - Arabic
    {
        "grade_level": 4,
        "subject": "arabic",
        "title_ar": "امتحان الفصل الأول - اللغة العربية",
        "description_ar": "امتحان شامل في اللغة العربية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما نوع الهمزة في كلمة 'أكل'؟",
                "options": ["همزة قطع", "همزة وصل", "همزة متوسطة", "همزة متطرفة"],
                "correct_answer": "همزة قطع",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما معنى كلمة 'اجتهد'؟",
                "options": ["كسل", "عمل بجد", "نام", "لعب"],
                "correct_answer": "عمل بجد",
                "order": 2
            }
        ]
    },
    # Grade 4 - Math
    {
        "grade_level": 4,
        "subject": "math",
        "title_ar": "امتحان الفصل الأول - الرياضيات",
        "description_ar": "امتحان في الكسور والهندسة",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما نصف العدد 10؟",
                "options": ["4", "5", "6", "7"],
                "correct_answer": "5",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم ضلع في المربع؟",
                "options": ["3", "4", "5", "6"],
                "correct_answer": "4",
                "order": 2
            }
        ]
    },
    # Grade 5 - Arabic
    {
        "grade_level": 5,
        "subject": "arabic",
        "title_ar": "امتحان الفصل الأول - اللغة العربية",
        "description_ar": "امتحان شامل في اللغة العربية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما نوع الجملة: 'إن العلم نور'؟",
                "options": ["جملة إن وأخواتها", "جملة كان وأخواتها", "جملة فعلية", "جملة اسمية"],
                "correct_answer": "جملة إن وأخواتها",
                "order": 1
            },
            {
                "question_type": "fill_blank",
                "question_text_ar": "____ العلم فريضة على كل مسلم",
                "correct_answer": "طلب",
                "order": 2
            }
        ]
    },
    # Grade 5 - Math
    {
        "grade_level": 5,
        "subject": "math",
        "title_ar": "امتحان الفصل الأول - الرياضيات",
        "description_ar": "امتحان في الكسور العشرية والهندسة",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما ناتج 0.5 + 0.3؟",
                "options": ["0.7", "0.8", "0.9", "1.0"],
                "correct_answer": "0.8",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما محيط المربع الذي طول ضلعه 5 سم؟",
                "options": ["15 سم", "20 سم", "25 سم", "30 سم"],
                "correct_answer": "20 سم",
                "order": 2
            }
        ]
    },
    # Science exams
    {
        "grade_level": 3,
        "subject": "science",
        "title_ar": "امتحان العلوم - الصف الثالث",
        "description_ar": "امتحان في العلوم الطبيعية",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم عدد أرجل العنكبوت؟",
                "options": ["6", "8", "10", "12"],
                "correct_answer": "8",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما لون الدم في جسم الإنسان؟",
                "options": ["أزرق", "أحمر", "أخضر", "أصفر"],
                "correct_answer": "أحمر",
                "order": 2
            }
        ]
    },
    # Islamic Education
    {
        "grade_level": 2,
        "subject": "islamic",
        "title_ar": "امتحان التربية الإسلامية - الصف الثاني",
        "description_ar": "امتحان في العقيدة والعبادات",
        "questions": [
            {
                "question_type": "multiple_choice",
                "question_text_ar": "كم عدد أركان الإسلام؟",
                "options": ["4", "5", "6", "7"],
                "correct_answer": "5",
                "order": 1
            },
            {
                "question_type": "multiple_choice",
                "question_text_ar": "ما أول ركن من أركان الإسلام؟",
                "options": ["الصلاة", "الشهادة", "الزكاة", "الصوم"],
                "correct_answer": "الشهادة",
                "order": 2
            }
        ]
    }
]

try:
    created_count = 0
    for exam_data in real_exams:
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
        print(f"\nSuccessfully created {created_count} exams!")
    except:
        print(f"\nSuccessfully created {created_count} exams!")
    
except Exception as e:
    db.rollback()
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
