def roadmap_agent(missing_skills):
    roadmap = []

    for skill in missing_skills:
        roadmap.append({
            "skill": skill,
            "duration": "7 days",
            "daily_plan": f"Practice {skill} for 1 hour daily"
        })

    return roadmap
