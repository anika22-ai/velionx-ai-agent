from app.agents.assessment import skill_assessment_agent
from app.agents.skill_gap import skill_gap_agent
from app.agents.roadmap import roadmap_agent
from app.agents.interview import interview_coach_agent
from app.agents.job_match import job_matching_agent

def velionx_pipeline(data):
    student = data.student
    job = data.job

    assessment = skill_assessment_agent(student)
    gap = skill_gap_agent(student, job)
    roadmap = roadmap_agent(gap["missing_skills"])
    interview = interview_coach_agent(student)
    job_match = job_matching_agent(student, job)

    return {
        "assessment": assessment,
        "skill_gap": gap,
        "roadmap": roadmap,
        "interview_feedback": interview,
        "job_match": job_match
    }
