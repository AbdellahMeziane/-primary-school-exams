from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.user import User
from app.auth import create_access_token
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

class GoogleAuthRequest(BaseModel):
    id_token: str
    email: str
    name: str
    picture: str = None

class GoogleAuthResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict

@router.post("/google", response_model=GoogleAuthResponse)
async def google_auth(
    request: GoogleAuthRequest,
    db: Session = Depends(get_db)
):
    """Authenticate user with Google OAuth"""
    # TODO: Verify Google ID token
    # For now, create or get user
    
    # Check if user exists
    user = db.query(User).filter(User.email == request.email).first()
    
    if not user:
        # Create new user
        username = request.email.split('@')[0]  # Use email prefix as username
        # Ensure username is unique
        counter = 1
        original_username = username
        while db.query(User).filter(User.username == username).first():
            username = f"{original_username}{counter}"
            counter += 1
        
        user = User(
            username=username,
            email=request.email,
            password_hash=None  # No password for Google auth
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    # Create access token
    access_token = create_access_token(data={"sub": user.username, "user_id": user.id})
    
    return GoogleAuthResponse(
        access_token=access_token,
        token_type="bearer",
        user={
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    )
