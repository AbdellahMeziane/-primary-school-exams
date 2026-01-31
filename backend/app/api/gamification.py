from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.models.gamification import Gamification, Badge
from app.models.user import User
from app.auth import get_optional_user
from pydantic import BaseModel

router = APIRouter()

class GamificationStats(BaseModel):
    current_streak: int
    total_xp: int
    current_level: int
    hearts: int
    last_activity_date: datetime

    class Config:
        from_attributes = True

class BadgeResponse(BaseModel):
    id: int
    badge_type: str
    earned_at: datetime

    class Config:
        from_attributes = True

class LeaderboardEntry(BaseModel):
    username: str
    total_xp: int
    current_level: int
    current_streak: int

    class Config:
        from_attributes = True

class CompleteExamRequest(BaseModel):
    exam_id: int
    score: int

def calculate_xp(score: int) -> int:
    """Calculate XP based on exam score"""
    base_xp = 50
    bonus_xp = int(score * 0.5)  # Bonus based on percentage
    return base_xp + bonus_xp

def calculate_level(total_xp: int) -> int:
    """Calculate level based on total XP"""
    # Level 1: 0-100 XP, Level 2: 101-250 XP, etc.
    if total_xp < 100:
        return 1
    elif total_xp < 250:
        return 2
    elif total_xp < 500:
        return 3
    elif total_xp < 1000:
        return 4
    else:
        return 5 + (total_xp - 1000) // 500

def update_streak(user_id: int, db: Session):
    """Update user's daily streak"""
    gamification = db.query(Gamification).filter(Gamification.user_id == user_id).first()
    if not gamification:
        return
    
    today = datetime.utcnow().date()
    last_activity = gamification.last_activity_date.date() if gamification.last_activity_date else None
    
    if last_activity:
        days_diff = (today - last_activity).days
        if days_diff == 0:
            # Already active today
            return
        elif days_diff == 1:
            # Consecutive day
            gamification.current_streak += 1
        else:
            # Streak broken
            gamification.current_streak = 1
    else:
        # First activity
        gamification.current_streak = 1
    
    gamification.last_activity_date = datetime.utcnow()
    db.commit()

def check_and_award_badges(user_id: int, gamification: Gamification, db: Session):
    """Check if user earned any badges and award them"""
    badges_earned = []
    
    # First exam badge
    if gamification.total_xp > 0:
        existing = db.query(Badge).filter(
            Badge.user_id == user_id,
            Badge.badge_type == "first_exam"
        ).first()
        if not existing:
            badge = Badge(user_id=user_id, badge_type="first_exam")
            db.add(badge)
            badges_earned.append("first_exam")
    
    # Perfect score badge (check recent exam)
    # This would need exam score data - simplified for now
    
    # Week streak badge
    if gamification.current_streak >= 7:
        existing = db.query(Badge).filter(
            Badge.user_id == user_id,
            Badge.badge_type == "week_streak"
        ).first()
        if not existing:
            badge = Badge(user_id=user_id, badge_type="week_streak")
            db.add(badge)
            badges_earned.append("week_streak")
    
    # Level up badges
    if gamification.current_level >= 5:
        existing = db.query(Badge).filter(
            Badge.user_id == user_id,
            Badge.badge_type == "level_5"
        ).first()
        if not existing:
            badge = Badge(user_id=user_id, badge_type="level_5")
            db.add(badge)
            badges_earned.append("level_5")
    
    db.commit()
    return badges_earned

@router.get("/stats", response_model=GamificationStats)
async def get_stats(
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Get user gamification stats"""
    if not current_user:
        # Return default stats for anonymous users
        return GamificationStats(
            current_streak=0,
            total_xp=0,
            current_level=1,
            hearts=5,
            last_activity_date=datetime.utcnow()
        )
    
    gamification = db.query(Gamification).filter(Gamification.user_id == current_user.id).first()
    if not gamification:
        # Create default gamification record
        gamification = Gamification(user_id=current_user.id)
        db.add(gamification)
        db.commit()
        db.refresh(gamification)
    
    return gamification

@router.post("/complete-exam")
async def complete_exam(
    request: CompleteExamRequest,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Record exam completion and award points"""
    if not current_user:
        return {"message": "Anonymous user - stats not saved"}
    
    gamification = db.query(Gamification).filter(Gamification.user_id == current_user.id).first()
    if not gamification:
        gamification = Gamification(user_id=current_user.id)
        db.add(gamification)
        db.commit()
        db.refresh(gamification)
    
    # Calculate and award XP
    xp_earned = calculate_xp(request.score)
    gamification.total_xp += xp_earned
    gamification.current_level = calculate_level(gamification.total_xp)
    
    # Update streak
    update_streak(current_user.id, db)
    
    # Check for badges
    badges_earned = check_and_award_badges(current_user.id, gamification, db)
    
    db.commit()
    db.refresh(gamification)
    
    return {
        "xp_earned": xp_earned,
        "total_xp": gamification.total_xp,
        "current_level": gamification.current_level,
        "current_streak": gamification.current_streak,
        "badges_earned": badges_earned
    }

@router.get("/badges", response_model=List[BadgeResponse])
async def get_badges(
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Get user badges"""
    if not current_user:
        return []
    
    badges = db.query(Badge).filter(Badge.user_id == current_user.id).order_by(Badge.earned_at.desc()).all()
    return badges

@router.get("/leaderboard", response_model=List[LeaderboardEntry])
async def get_leaderboard(limit: int = 10, db: Session = Depends(get_db)):
    """Get leaderboard"""
    gamifications = db.query(Gamification).join(User).order_by(
        Gamification.total_xp.desc()
    ).limit(limit).all()
    
    entries = []
    for g in gamifications:
        entries.append(LeaderboardEntry(
            username=g.user.username,
            total_xp=g.total_xp,
            current_level=g.current_level,
            current_streak=g.current_streak
        ))
    
    return entries
