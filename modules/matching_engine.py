
def compare_skills(resume_skills, job_skills):
    """
    Compare resume skills with job requirements.
    """

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched_skills = sorted(resume_set.intersection(job_set))
    missing_skills = sorted(job_set.difference(resume_set))
    extra_skills = sorted(resume_set.difference(job_set))

    if job_set:
        match_score = round(
            (len(matched_skills) / len(job_set)) * 100,
            2
        )
    else:
        match_score = 0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "match_score": match_score
    }
