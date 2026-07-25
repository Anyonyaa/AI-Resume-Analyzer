import os
import shutil
import tempfile

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import ResumeAnalysis
from parser import extract_text
from skills import extract_skills
from ats import calculate_ats_score
from suggestions import generate_suggestions


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

Base.metadata.create_all(bind=engine)


# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FRONTEND_FOLDER = os.path.abspath(
    os.path.join(BASE_DIR, "..", "frontend")
)

UPLOAD_FOLDER = os.path.join(
    tempfile.gettempdir(),
    "ai_resume_analyzer_uploads"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# --------------------------------------------------
# FASTAPI
# --------------------------------------------------

app = FastAPI(
    title="AI Resume Analyzer",
    description="Analyze resumes against job descriptions",
    version="1.0.0"
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# HOME API
# --------------------------------------------------

@app.get("/api")
def api_home():
    return {
        "message": "AI Resume Analyzer API is running!"
    }


# --------------------------------------------------
# ANALYZE RESUME
# --------------------------------------------------

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    extension = os.path.splitext(
        resume.filename
    )[1].lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    file_path = os.path.join(
        UPLOAD_FOLDER,
        resume.filename
    )

    try:

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(
                resume.file,
                buffer
            )

        resume_text = extract_text(
            file_path
        )

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the resume."
            )

        skills = extract_skills(
            resume_text
        )

        ats_score = calculate_ats_score(
            resume_text,
            job_description
        )

        suggestions = generate_suggestions(
            resume_text,
            job_description
        )

        db: Session = SessionLocal()

        try:

            record = ResumeAnalysis(
                filename=resume.filename,
                ats_score=ats_score,
                skills=", ".join(skills),
                suggestions="\n".join(suggestions)
            )

            db.add(record)
            db.commit()
            db.refresh(record)

        finally:

            db.close()

        return {
            "filename": resume.filename,
            "ats_score": ats_score,
            "skills": skills,
            "suggestions": suggestions
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(error)}"
        )

    finally:

        if os.path.exists(file_path):

            try:
                os.remove(file_path)
            except Exception:
                pass


# --------------------------------------------------
# ANALYSIS HISTORY
# --------------------------------------------------

@app.get("/history")
def history():

    db: Session = SessionLocal()

    try:

        records = db.query(
            ResumeAnalysis
        ).all()

        result = []

        for record in records:

            result.append({
                "id": record.id,
                "filename": record.filename,
                "ats_score": record.ats_score,
                "skills": (
                    record.skills.split(", ")
                    if record.skills
                    else []
                ),
                "suggestions": (
                    record.suggestions.split("\n")
                    if record.suggestions
                    else []
                )
            })

        return result

    finally:

        db.close()


# --------------------------------------------------
# SERVE FRONTEND
# --------------------------------------------------

if not os.path.exists(FRONTEND_FOLDER):

    raise RuntimeError(
        f"Frontend folder not found: {FRONTEND_FOLDER}"
    )


app.mount(
    "/",
    StaticFiles(
        directory=FRONTEND_FOLDER,
        html=True
    ),
    name="frontend"
)