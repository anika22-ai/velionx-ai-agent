def skill_assessment_agent(student):
    score = student.aptitude_score

    if score >= 75:
        level = "Strong"
    elif score >= 50:
        level = "Average"
    else:
        level = "Needs Improvement"

    return {
        "readiness_level": level,
        "readiness_score": score
    }
