# 🤖 AI Resume Analyzer

An AI-powered web application that analyzes resumes against job descriptions and provides an ATS-style score, detected skills, and improvement suggestions.

## 🚀 Features

* 📄 Upload resumes in **PDF or DOCX** format
* 📝 Enter a target job description
* 📊 Generate an **ATS-style resume score**
* 🔍 Detect relevant skills from the resume
* 💡 Provide suggestions for improving the resume
* 💾 Store analysis data using SQLite
* 🌐 Interactive frontend interface
* ⚡ FastAPI backend with REST API endpoints

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* FastAPI

### Database

* SQLite

### Libraries / Tools

* PyPDF2 / PDF parsing
* python-docx / DOCX parsing
* Uvicorn
* REST API
* Git & GitHub

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── main.py
│   ├── ats.py
│   ├── skills.py
│   ├── parser.py
│   ├── suggestions.py
│   ├── database.py
│   ├── models.py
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
```

## ⚙️ How It Works

The application follows this workflow:

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
Job Description Input
      ↓
Skill Detection
      ↓
ATS Score Calculation
      ↓
Resume Analysis
      ↓
Suggestions for Improvement
```

## 📊 ATS Analysis

The application evaluates the resume based on factors such as:

* Relevant skills
* Job description matching
* Keyword presence
* Resume content relevance

The result is presented as an ATS-style score along with detected skills and suggestions.

## 💻 Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 5. Start the FastAPI server

```bash
python -m uvicorn main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

### 6. Open the application

Open the frontend:

```text
frontend/index.html
```

You can also access the FastAPI documentation at:

```text
http://127.0.0.1:8000/docs
```

## 🧪 Example Workflow

1. Select a PDF or DOCX resume.
2. Enter a job description.
3. Click **Analyze Resume**.
4. The application processes the resume.
5. The result displays:

   * ATS Score
   * Skills Found
   * Suggestions

## 🔐 Privacy

Uploaded resume files are processed locally by the application and are not intended to be committed to the GitHub repository.

The `.gitignore` file prevents uploaded resume files from being tracked by Git.

## 🔮 Future Improvements

* 🤖 Integrate advanced NLP / LLM-based resume analysis
* 📈 Improve ATS scoring accuracy
* 🎯 Add job-specific resume recommendations
* 📄 Generate optimized resumes
* 👤 Add user authentication
* ☁️ Deploy the application online
* 📊 Add analysis history and dashboards

## 📚 What I Learned

Through this project, I practiced:

* Building REST APIs using FastAPI
* Connecting frontend and backend
* Processing PDF and DOCX files
* Extracting and analyzing text
* Implementing ATS-style scoring logic
* Skill detection
* SQLite database integration
* Git and GitHub project management
* Structuring a full-stack application

## 👩‍💻 Author

**Anonyyaa Kandula**

B.Tech Computer Science & Engineering Student

---

⭐ If you find this project useful, consider giving it a star!
