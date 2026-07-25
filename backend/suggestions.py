from skills import extract_skills


def generate_suggestions(resume_text: str, job_description: str):
    """
    Generate resume improvement suggestions.
    """

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    suggestions = []

    missing_skills = [
        skill for skill in jd_skills
        if skill not in resume_skills
    ]

    if missing_skills:
        suggestions.append(
            "Add these relevant skills if you have experience: "
            + ", ".join(missing_skills)
        )

    if "Projects" not in resume_text and "projects" not in resume_text:
        suggestions.append(
            "Include a Projects section with measurable achievements."
        )

    if "Education" not in resume_text and "education" not in resume_text:
        suggestions.append(
            "Include an Education section."
        )

    if "Experience" not in resume_text and "experience" not in resume_text:
        suggestions.append(
            "Add internships, freelance work, or other relevant experience."
        )

    if len(resume_text.split()) < 250:
        suggestions.append(
            "Your resume is quite short. Add more relevant details, projects, and achievements."
        )

    if not suggestions:
        suggestions.append(
            "Excellent! Your resume matches the job description well."
        )

    return suggestions