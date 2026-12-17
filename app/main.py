


import sys
from pathlib import Path

# Find the main SkillRadarAI project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Add the project folder to Python's search path
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import matplotlib.pyplot as plt

from modules.resume_parser import extract_resume_text
from modules.job_analyzer import clean_job_description
from modules.skill_extractor import extract_skills
from modules.matching_engine import compare_skills
from modules.career_recommender import generate_career_recommendations
from modules.roadmap_generator import generate_learning_roadmap
from modules.report_generator import generate_pdf_report




st.set_page_config(
    page_title="SkillRadar AI",
    page_icon="🎯",
    layout="wide"
)

# Custom styling


st.markdown("""
<style>


/* Main application */
.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

/* General text visibility */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #F1F5F9;
}

/* Input labels */
.stTextArea label,
.stFileUploader label {
    color: #FFFFFF !important;
}

/* Text input areas */
.stTextArea textarea {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #475569 !important;
    caret-color: white;
}

/* Placeholder text */
.stTextArea textarea::placeholder {
    color: #CBD5E1 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #151A25;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

/* Hero section */
.hero {
    padding: 30px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #312E81);
    border: 1px solid #3730A3;
    margin-bottom: 25px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 38px;
}

.hero p {
    color: #CBD5E1 !important;
    font-size: 16px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: #171E2B;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #293548;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* Buttons */
.stButton button {
    background-color: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
}


/* Success and information messages */
[data-testid="stAlert"] {
    background-color: #1E293B !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
    color: #FFFFFF !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #FFFFFF !important;
}


/* PDF Upload Area */
[data-testid="stFileUploader"] {
    background-color: #1E293B !important;
    border: 1px solid #475569 !important;
    border-radius: 12px;
    padding: 15px;
}

/* Upload instructions */
[data-testid="stFileUploader"] section {
    background-color: #1E293B !important;
}

[data-testid="stFileUploader"] section * {
    color: #FFFFFF !important;
}

/* Browse files button */
[data-testid="stFileUploader"] button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* Drag and drop text */
[data-testid="stFileUploaderDropzoneInstructions"] {
    color: #FFFFFF !important;
}

/* Force dark styling on alerts */
[data-testid="stAlert"] {
    background: #1E293B !important;
    background-color: #1E293B !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] * {
    color: #FFFFFF !important;
}

/* Uploaded file display */
[data-testid="stFileUploaderFile"] {
    background-color: #1E293B !important;
    border: 1px solid #475569 !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #FFFFFF !important;
}

/* Upload area */
[data-testid="stFileUploaderDropzone"] {
    background-color: #1E293B !important;
    border: 1px dashed #64748B !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #FFFFFF !important;
}



/* Custom dark success message */
.custom-success {
    background-color: #142D27;
    color: #86EFAC;
    border: 1px solid #166534;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 12px 0;
    font-weight: 600;
}

/* Custom dark warning message */
.custom-warning {
    background-color: #332719;
    color: #FDE68A;
    border: 1px solid #92400E;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 12px 0;
    font-weight: 600;
}


</style>
""", unsafe_allow_html=True)



def show_success(message):
    st.markdown(
        f'<div class="custom-success">{message}</div>',
        unsafe_allow_html=True
    )


def show_warning(message):
    st.markdown(
        f'<div class="custom-warning">{message}</div>',
        unsafe_allow_html=True
    )





# Sidebar
st.sidebar.title("🎯 SkillRadar AI")
st.sidebar.caption("Career Intelligence Platform")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Resume Analysis", "Skill Gap", "Career Roadmap"]
)

# Hero section
st.markdown("""
<div class="hero">
    <h1>Welcome to SkillRadar AI</h1>
    <p>
        Understand your career potential.
        Discover skill gaps. Move closer to your dream job.
    </p>
    <p>AI-powered career intelligence for everyone.</p>
</div>
""", unsafe_allow_html=True)


# Dashboard
if page == "Dashboard":

    st.subheader("Career Dashboard")

    resume_uploaded = "resume_skills" in st.session_state
    resume_skills = st.session_state.get("resume_skills", [])
    match_score = st.session_state.get("match_score")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Resume Status",
        "Uploaded" if resume_uploaded else "Not Uploaded"
    )

    col2.metric(
        "Skills Identified",
        len(resume_skills)
    )

    col3.metric(
        "Job Match Score",
        f"{match_score}%" if match_score is not None else "Not Available"
    )

    st.divider()
    st.subheader("Skill Match Overview")

    job_skills = st.session_state.get("job_skills", [])
    missing_skills = st.session_state.get("missing_skills", [])

    if job_skills:
        matched_count = len(job_skills) - len(missing_skills)

        fig, ax = plt.subplots()

        ax.bar(
            ["Matched Skills", "Missing Skills"],
            [matched_count, len(missing_skills)]
        )

        ax.set_ylabel("Number of Skills")
        ax.set_title("Resume vs Job Requirements")

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.info("Analyze a job description to see your skill match chart.")
    
    st.divider()

    st.subheader("Get Started")

    st.info(
        "Upload your resume and add a job description "
        "to begin your career analysis."
    )

    st.write("**Your workflow**")

    step1, step2, step3 = st.columns(3)

    step1.markdown("### 01")
    step1.write("Upload your resume")

    step2.markdown("### 02")
    step2.write("Add a job description")

    step3.markdown("### 03")
    step3.write("Discover your career insights")


# Resume Analysis

elif page == "Resume Analysis":

    st.subheader("Resume Analysis")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file:

        show_success("Resume uploaded successfully!")

        st.write("File name:", uploaded_file.name)

        with st.spinner("Extracting resume text..."):

            resume_text, error = extract_resume_text(uploaded_file)

        if error:
            st.error(error)

        else:
            

            st.subheader("Extracted Resume Text")

            st.text_area(
                "Resume Content",
                value=resume_text,
                height=350
            )
            

            st.subheader("Skills Identified in Your Resume")

            resume_skills = extract_skills(resume_text)
            
            st.session_state["resume_skills"] = resume_skills

            if resume_skills:
                show_success(f"Found {len(resume_skills)} skills")

                st.write(", ".join(resume_skills))

            else:
                show_warning("No known technical skills found in this resume.")
            

# Skill Gap

# Skill Gap
elif page == "Skill Gap":

    st.subheader("Job Description Analysis")

    job_description = st.text_area(
        "Paste the Job Description",
        placeholder="Paste the complete job description here...",
        height=250
    )

    if st.button("Analyze Job Description"):

        cleaned_text, error = clean_job_description(job_description)

        if error:
            st.error(error)

        else:
            show_success("Job description validated successfully!")

            st.subheader("Cleaned Job Description")

            st.text_area(
                "Processed Text",
                value=cleaned_text,
                height=200
            )

            st.subheader("Required Skills")

            
            job_skills = extract_skills(cleaned_text)

            st.session_state.pop("match_score", None)
            st.session_state.pop("missing_skills", None)
            st.session_state.pop("job_skills", None)

            # Save job skills
            st.session_state["job_skills"] = job_skills


            if job_skills:
                show_success(f"Found {len(job_skills)} required skills")
                st.write(", ".join(job_skills))
            else:
                show_warning("No known technical skills found in this job description.")

            st.divider()
            st.subheader("Resume vs Job Match")

            resume_skills = st.session_state.get("resume_skills", [])

            if not resume_skills:
                show_warning("Please upload your resume first in Resume Analysis.")

            elif job_skills:

                results = compare_skills(resume_skills, job_skills)

                # Save match results for Career Roadmap
                st.session_state["match_score"] = results["match_score"]
                st.session_state["missing_skills"] = results["missing_skills"]

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Match Score",
                    f"{results['match_score']}%"
                )

                col2.metric(
                    "Matched Skills",
                    len(results["matched_skills"])
                )

                col3.metric(
                    "Missing Skills",
                    len(results["missing_skills"])
                )

                st.subheader("Matched Skills")
                show_success(", ".join(results["matched_skills"]) or "None")

                st.subheader("Missing Skills")

                if results["missing_skills"]:
                    show_warning(", ".join(results["missing_skills"]))
                else:
                    show_success("Excellent! No missing skills identified.")

                st.subheader("Additional Resume Skills")
                st.write(", ".join(results["extra_skills"]) or "None")



# Career Roadmap

elif page == "Career Roadmap":
    st.subheader("Your Career Roadmap")

    if "resume_skills" not in st.session_state:
        st.info("Please upload and analyze your resume first.")

    elif not st.session_state.get("job_skills"):
        st.info("Please analyze a job description first.")

    else:
        result = generate_career_recommendations(
            st.session_state["resume_skills"],
            st.session_state["job_skills"],
            st.session_state.get("missing_skills", []),
            st.session_state.get("match_score", 0)
        )

        st.metric("Career Readiness", result["candidate_level"])
        st.metric("Job Match Score", f'{result["match_score"]}%')

        st.markdown("### Recommended Next Steps")

        for recommendation in result["recommendations"]:
            st.write(f"📌 {recommendation}")

        st.divider()
        st.markdown("### Your Personalized Learning Roadmap")

        roadmap = generate_learning_roadmap(
            st.session_state.get("missing_skills", [])
        )

        if roadmap:
            for item in roadmap:
                st.markdown(f"#### {item['skill']}")
                st.write(f"**Priority:** {item['priority']}")
                st.write(f"**Estimated Time:** {item['estimated_time']}")
                st.write(f"**Practice Project:** {item['project']}")
                st.markdown(f"[Free Learning Resource]({item['resource']})")
                st.divider()
        else:
            st.success(
                "No skill gaps found! Focus on building projects "
                "and interview preparation."
            )
        st.divider()
        st.subheader("Download Your Career Report")

        missing_skills = st.session_state.get("missing_skills", [])
        matched_skills = [
            skill for skill in st.session_state["job_skills"]
            if skill not in missing_skills
        ]

        pdf_report = generate_pdf_report(
            resume_skills=st.session_state["resume_skills"],
            job_skills=st.session_state["job_skills"],
            match_score=result["match_score"],
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            recommendations=result["recommendations"],
            roadmap=roadmap
        )

        st.download_button(
            label="Download Career Analysis Report",
            data=pdf_report,
            file_name="SkillRadar_AI_Career_Report.pdf",
            mime="application/pdf"
        )