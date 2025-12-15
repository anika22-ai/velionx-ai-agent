def skill_gap_agent(student, job):
    student_skills = set(student.skills)
    job_skills = set(job.required_skills)

    missing_skills = list(job_skills - student_skills)

    gap_percentage = int(
        (len(missing_skills) / len(job_skills)) * 100
    )

    return {
        "missing_skills": missing_skills,
        "gap_percentage": gap_percentage
    }
