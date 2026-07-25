from skills import extract_skills


def calculate_ats_score(
    resume_text: str,
    job_description: str
):
    """
    Calculate ATS score based on matching
    skills between resume and job description.
    """

    if not resume_text or not job_description:
        return 0

    resume_skills = set(
        skill.lower()
        for skill in extract_skills(resume_text)
    )

    jd_skills = set(
        skill.lower()
        for skill in extract_skills(job_description)
    )

    if not jd_skills:
        return 0

    matched_skills = resume_skills.intersection(
        jd_skills
    )

    score = (
        len(matched_skills)
        / len(jd_skills)
    ) * 100

    return round(score)