from pydantic import BaseModel
from typing import List, Optional

class ResumeData(BaseModel):
    name: str
    experience: List[str]
    skills: List[str]
    education: Optional[List[str]] = None

class JobDescription(BaseModel):
    job_title: str
    company: str
    job_description_text: str
    required_skills: Optional[List[str]] = None

class TailoredResume(BaseModel):
    tailored_content: str
    ats_score: int
    missing_skills: Optional[List[str]] = None
