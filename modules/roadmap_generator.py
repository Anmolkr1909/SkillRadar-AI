
def generate_learning_roadmap(missing_skills):
    """
    Generate a free, practical learning roadmap for missing skills.
    """

    roadmap = []

    learning_resources = {
        "Python": "https://www.python.org/about/gettingstarted/",
        "SQL": "https://www.w3schools.com/sql/",
        "Machine Learning": "https://www.kaggle.com/learn/intro-to-machine-learning",
        "Deep Learning": "https://www.deeplearning.ai/",
        "NLP": "https://www.nltk.org/",
        "Data Analysis": "https://www.kaggle.com/learn/data-cleaning",
        "Pandas": "https://pandas.pydata.org/docs/getting_started/",
        "NumPy": "https://numpy.org/learn/",
        "Streamlit": "https://docs.streamlit.io/",
        "Git": "https://git-scm.com/doc",
        "GitHub": "https://docs.github.com/en/get-started",
        "Flask": "https://flask.palletsprojects.com/",
        "FastAPI": "https://fastapi.tiangolo.com/tutorial/",
        "RAG": "https://www.pinecone.io/learn/retrieval-augmented-generation/",
        "Computer Vision": "https://opencv.org/university/"
    }

    high_priority_skills = [
        "Python", "SQL", "Machine Learning",
        "Deep Learning", "NLP"
    ]

    project_suggestions = {
    "Python": "Build a file automation tool.",
    "SQL": "Build a student database management system.",
    "Machine Learning": "Build a house price prediction model.",
    "Deep Learning": "Build an image classification model.",
    "NLP": "Build a sentiment analysis application.",
    "Pandas": "Build a data analysis dashboard.",
    "NumPy": "Build a numerical data analysis project.",
    "Streamlit": "Build an interactive web application.",
    "Git": "Manage and version-control a Python project.",
    "GitHub": "Publish a complete project repository.",
    "RAG": "Build a document question-answering system.",
    "Computer Vision": "Build an image detection application.",
    "FastAPI": "Build a REST API for an ML model.",
    "Flask": "Build a simple web application."
}   
    
    for skill in missing_skills:

        if skill in high_priority_skills:
            priority = "High"
            estimated_time = "2–3 weeks"
        else:
            priority = "Medium"
            estimated_time = "1–2 weeks"

        resource = learning_resources.get(
            skill,
            "https://www.google.com/search?q="
            + skill.replace(" ", "+") + "+free+tutorial"
        )

        roadmap.append({
            "skill": skill,
            "priority": priority,
            "estimated_time": estimated_time,
            "resource": resource,
            "project": f"Build a practical project using {skill}."
        })

    return roadmap
