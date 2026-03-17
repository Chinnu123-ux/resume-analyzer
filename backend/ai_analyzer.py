import re
import random

# 🔥 Skill Database
SKILLS_DB = [
    "python", "java", "c++", "javascript", "react", "node",
    "mongodb", "sql", "machine learning", "data analysis",
    "html", "css", "git", "flask", "django"
]

# -----------------------------
# 🔹 Extract Skills (Dynamic)
# -----------------------------
def extract_skills(text):
    text = text.lower()
    words = set(text.split())

    found = []
    for skill in SKILLS_DB:
        if skill in text or skill in words:
            found.append(skill)

    return list(set(found))


# -----------------------------
# 🚀 MAIN ANALYZER
# -----------------------------
def analyze_resume(resume_text):
    text = resume_text.lower()

    found_skills = extract_skills(text)
    missing_skills = [s for s in SKILLS_DB if s not in found_skills]

    # 🔹 SCORE CALCULATION
    skill_score = int((len(found_skills) / len(SKILLS_DB)) * 60)
    project_score = 20 if "project" in text or "developed" in text else 5
    impact_score = 20 if re.search(r"\d+", text) else 5

    total_score = min(skill_score + project_score + impact_score, 100)

    # -----------------------------
    # 🔥 STRENGTHS (DYNAMIC)
    # -----------------------------
    strengths = []

    strength_templates = [
        "Strong skills in {skills}",
        "Good knowledge of {skills}",
        "Experience with {skills}"
    ]

    if found_skills:
        strengths.append(
            random.choice(strength_templates).format(
                skills=", ".join(found_skills[:3])
            )
        )

    if project_score > 10:
        strengths.append("Good project experience")

    if impact_score > 10:
        strengths.append("Shows measurable results")

    # -----------------------------
    # 🔥 WEAKNESSES
    # -----------------------------
    weaknesses = []

    if len(found_skills) <= 2:
        weaknesses.append("Very few relevant skills")
    elif len(found_skills) <= 4:
        weaknesses.append("Limited skill variety")

    if project_score <= 10:
        weaknesses.append("No strong projects mentioned")

    if impact_score <= 10:
        weaknesses.append("No measurable achievements")

    # 🔹 Experience check
    experience_keywords = ["intern", "experience", "worked", "company"]
    if not any(word in text for word in experience_keywords):
        weaknesses.append("No work experience mentioned")

    # -----------------------------
    # 🔥 SUGGESTIONS
    # -----------------------------
    suggestions = []

    if missing_skills:
        suggestions.append(
            f"Add {missing_skills[0]} to improve profile"
        )

    if impact_score <= 10:
        suggestions.append("Add numbers to achievements")

    if project_score <= 10:
        suggestions.append("Include strong projects")

    if not any(word in text for word in experience_keywords):
        suggestions.append("Add internship or work experience")

    # -----------------------------
    # FINAL RESPONSE
    # -----------------------------
    return str({
        "score": total_score,
        "strengths": strengths[:3],
        "weaknesses": weaknesses[:3],
        "suggestions": suggestions[:3]
    }).replace("'", '"')