from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.api import exams, users, gamification, algerian_api, google_auth

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Algerian Primary School Exam API",
    description="API for Algerian primary school exam website",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vue dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(exams.router, prefix="/api/exams", tags=["exams"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(gamification.router, prefix="/api/gamification", tags=["gamification"])
app.include_router(algerian_api.router, prefix="/api/exams/algerian-api", tags=["algerian-api"])
app.include_router(google_auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/")
async def root():
    return {"message": "Algerian Primary School Exam API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
