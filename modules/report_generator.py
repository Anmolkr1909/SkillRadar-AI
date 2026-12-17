
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def generate_pdf_report(
    resume_skills,
    job_skills,
    match_score,
    matched_skills,
    missing_skills,
    recommendations,
    roadmap
):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#1D4ED8"),
        spaceAfter=15
    )

    story = [
        Paragraph("SkillRadar AI", title_style),
        Paragraph("Career Analysis Report", styles["Heading2"]),
        Spacer(1, 15),
        Paragraph(f"<b>Job Match Score:</b> {match_score}%", styles["BodyText"]),
        Spacer(1, 12)
    ]

    sections = [
        ("Resume Skills", resume_skills),
        ("Required Job Skills", job_skills),
        ("Matched Skills", matched_skills),
        ("Missing Skills", missing_skills)
    ]

    for heading, skills in sections:
        story.append(Paragraph(escape(heading), styles["Heading2"]))
        story.append(Paragraph(
            escape(", ".join(skills)) if skills else "None",
            styles["BodyText"]
        ))
        story.append(Spacer(1, 10))

    story.append(Paragraph("Career Recommendations", styles["Heading2"]))

    for recommendation in recommendations:
        story.append(Paragraph(
            "- " + escape(recommendation),
            styles["BodyText"]
        ))
        story.append(Spacer(1, 5))

    story.append(Paragraph("Learning Roadmap", styles["Heading2"]))

    for item in roadmap:
        story.append(Paragraph(
            f"<b>{escape(item['skill'])}</b>",
            styles["BodyText"]
        ))
        story.append(Paragraph(
            f"Priority: {escape(item['priority'])}",
            styles["BodyText"]
        ))
        story.append(Paragraph(
            f"Estimated Time: {escape(item['estimated_time'])}",
            styles["BodyText"]
        ))
        story.append(Paragraph(
            f"Practice Project: {escape(item['project'])}",
            styles["BodyText"]
        ))
        story.append(Spacer(1, 10))

    document.build(story)

    buffer.seek(0)
    return buffer.getvalue()
