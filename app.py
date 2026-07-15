from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Resume Objective Generator API",
    description="Generate professional resume objectives based on user details.",
    version="1.0.0"
)


# -----------------------------
# Request Model
# -----------------------------
class ResumeInput(BaseModel):
    name: str
    job_role: str
    skills: List[str]
    experience: Optional[int] = 0
    education: str
    career_goal: str


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Welcome to Resume Objective Generator API",
        "status": "Running"
    }


# -----------------------------
# Generate Resume Objective
# -----------------------------
@app.post("/generate-objective")
def generate_objective(data: ResumeInput):

    skills = ", ".join(data.skills)

    if data.experience == 0:
        objective = (
            f"Motivated and enthusiastic {data.education} graduate aspiring to work as a "
            f"{data.job_role}. Possess strong knowledge of {skills}. "
            f"Eager to contribute to organizational success while continuously enhancing "
            f"technical and professional skills. Seeking opportunities to {data.career_goal}."
        )

    elif data.experience < 3:
        objective = (
            f"Dedicated {data.job_role} with {data.experience} year(s) of experience and "
            f"expertise in {skills}. Passionate about delivering high-quality solutions and "
            f"continuously improving technical abilities. Looking for opportunities to "
            f"{data.career_goal}."
        )

    else:
        objective = (
            f"Results-driven {data.job_role} with over {data.experience} years of experience "
            f"specializing in {skills}. Proven ability to deliver innovative solutions, "
            f"collaborate with cross-functional teams, and achieve business goals. "
            f"Seeking a challenging role to {data.career_goal} while contributing to "
            f"organizational growth."
        )

    return {
        "name": data.name,
        "resume_objective": objective
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }