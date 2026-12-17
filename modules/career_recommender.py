
def generate_career_recommendations(
    resume_skills,
    job_skills,
    missing_skills,
    match_score
):
    """
    Generate career recommendations using Python rules.
    """

    recommendations = []

    if not missing_skills:
        recommendations.append(
            "Your resume covers all identified job skills. "
            "Focus on practical projects and interview preparation."
        )

    else:
        recommendations.append(
            "Focus on learning the missing skills identified "
            "in your job description."
        )

        for skill in missing_skills:
            recommendations.append(
                f"Learn {skill} and practice it through a small project."
            )

    if match_score < 40:
        level = "Beginner"
    elif match_score < 70:
        level = "Intermediate"
    else:
        level = "Good skill alignment"

    return {
        "candidate_level": level,
        "match_score": match_score,
        "recommendations": recommendations
    }

