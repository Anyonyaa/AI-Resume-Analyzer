import re


SKILLS_DATABASE = [
    # Programming Languages
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "go",
    "rust",
    "php",
    "ruby",
    "kotlin",
    "swift",

    # Web Technologies
    "html",
    "css",
    "bootstrap",
    "tailwind",
    "react",
    "angular",
    "vue",
    "node.js",
    "express",
    "fastapi",
    "django",
    "flask",

    # Databases
    "mysql",
    "postgresql",
    "sqlite",
    "mongodb",
    "oracle",
    "firebase",
    "sql",

    # Cloud and DevOps
    "aws",
    "azure",
    "gcp",
    "docker",
    "kubernetes",
    "git",
    "github",
    "jenkins",

    # Data Science and AI
    "numpy",
    "pandas",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "keras",
    "opencv",
    "machine learning",
    "deep learning",
    "artificial intelligence",

    # Other
    "rest api",
    "json",
    "linux",
    "postman",
    "figma",
    "excel"
]


def extract_skills(text: str):
    """
    Extract technical skills from text.
    """

    if not text:
        return []

    text = text.lower()

    text = text.replace("node js", "node.js")
    text = text.replace("c plus plus", "c++")
    text = text.replace("c sharp", "c#")

    found_skills = []

    for skill in SKILLS_DATABASE:

        skill_lower = skill.lower()

        escaped_skill = re.escape(skill_lower)

        pattern = rf"(?<![a-z0-9]){escaped_skill}(?![a-z0-9])"

        if re.search(pattern, text):
            found_skills.append(skill.title())

    return sorted(set(found_skills))