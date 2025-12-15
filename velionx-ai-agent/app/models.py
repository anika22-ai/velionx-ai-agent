from pydantic import BaseModel
from typing import List

# -----------------------------
# STUDENT MODEL
# -----------------------------
class StudentProfile(BaseModel):
    name: str
    skills: List[str]
    target_role: str
    communication_level: str  # low / medium / high
    aptitude_score: int       # 0 to 100

# -----------------------------
# JOB MODEL
# -----------------------------
class JobRole(BaseModel):
    company: str
    required_skills: List[str]

# -----------------------------
# SINGLE REQUEST BODY MODEL
# -----------------------------
class VelionxRequest(BaseModel):
    student: StudentProfile
    job: JobRole
