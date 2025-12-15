def interview_coach_agent(student):
    feedback = []

    if student.communication_level == "low":
        feedback.append("Improve clarity and confidence")
        confidence_score = 5

    elif student.communication_level == "medium":
        feedback.append("Improve structured answers")
        confidence_score = 7

    else:
        feedback.append("Strong communication")
        confidence_score = 9

    feedback.append("Practice mock interviews daily")

    return {
        "feedback": feedback,
        "confidence_score": confidence_score
    }
