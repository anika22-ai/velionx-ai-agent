def job_matching_agent(student, job):
    matched_skills = set(student.skills) & set(job.required_skills)

    match_probability = int(
        (len(matched_skills) / len(job.required_skills)) * 100
    )

    return {
        "match_probability": match_probability,
        "matched_skills": list(matched_skills)
    }
