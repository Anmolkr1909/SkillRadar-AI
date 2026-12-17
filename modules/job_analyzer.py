
def clean_job_description(job_description):
    """
    Clean and validate the job description.
    """

    if not job_description:
        return None, "Please enter a job description."

    cleaned_text = " ".join(job_description.split())

    if len(cleaned_text) < 50:
        return None, "Job description is too short. Please enter at least 50 characters."

    return cleaned_text, None
