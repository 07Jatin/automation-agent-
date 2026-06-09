from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict

from backend.config import ResumeData, JobDescription, TailoredResume
from backend.resume_tailor import generate_tailored_resume
from backend.playwright_bot import search_jobs

app = FastAPI(title="Fresher Visibility & Automation Agent API")

class TailorRequest(BaseModel):
    base_resume: ResumeData
    job_description: JobDescription

class SearchRequest(BaseModel):
    job_title: str

@app.post("/tailor", response_model=TailoredResume)
async def tailor_resume(request: TailorRequest):
    try:
        tailored = generate_tailored_resume(request.base_resume, request.job_description)
        return tailored
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search", response_model=Dict[str, List[str]])
async def perform_job_search(request: SearchRequest):
    try:
        results = await search_jobs(request.job_title)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.api_server:app", host="0.0.0.0", port=8000, reload=True)
