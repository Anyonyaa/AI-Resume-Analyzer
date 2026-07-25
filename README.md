# 🤖 AI Resume Analyzer

An AI-powered resume analysis web application that evaluates a resume against a job description and provides an ATS score, detected skills, and improvement suggestions.

## 🚀 Features

- 📄 Upload resumes in PDF or DOCX format
- 📝 Enter a job description
- 🎯 Calculate an ATS compatibility score
- 🧠 Detect technical skills from the resume
- 🔍 Compare resume skills with job requirements
- 💡 Generate resume improvement suggestions
- 💾 Store analysis results using SQLite
- 🌐 Interactive web-based frontend
- ⚡ FastAPI backend for resume processing

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- FastAPI
- Uvicorn

### Database
- SQLite
- SQLAlchemy

### Resume Processing
- PyPDF2
- python-docx

## 📁 Project Structure

```text
AI Resume Analyzer/
│
├── backend/
│   ├── main.py
│   ├── ats.py
│   ├── database.py
│   ├── models.py
│   ├── parser.py
│   ├── skills.py
│   ├── suggestions.py
│   ├── requirements.txt
│   └── uploads/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md