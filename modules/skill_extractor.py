
import re


# Technical skills supported by SkillRadar AI
SKILL_LIST = [
    "python",
    "java",
    "c++",
    "sql",
    "mysql",
    "machine learning",
    "deep learning",
    "natural language processing",
    "nlp",
    "computer vision",
    "generative ai",
    "artificial intelligence",
    "rag",
    "langchain",
    "llm",
    "large language models",
    "streamlit",
    "flask",
    "django",
    "fastapi",
    "rest api",
    "git",
    "github",
    "docker",
    "numpy",
    "pandas",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "opencv",
    "mongodb",
    "data analysis",
    "data preprocessing",
    "html",
    "css",
    "javascript"
]


def extract_skills(text):
    """
    Identify known technical skills in a text.
    """

    if not text:
        return []

    text = text.lower()

    found_skills = []

    for skill in SKILL_LIST:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(set(found_skills))
