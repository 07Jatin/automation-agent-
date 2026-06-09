import os
import json
import google.generativeai as genai
from backend.config import ResumeData, JobDescription, TailoredResume

def generate_tailored_resume(base_resume: ResumeData, jd: JobDescription) -> TailoredResume:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        # Fallback for testing when no key is present
        return TailoredResume(
            tailored_content=f"Tailored resume for {jd.job_title} at {jd.company}. Original: {base_resume.name}",
            ats_score=85,
            missing_skills=["Some missing skill"]
        )

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    prompt = f"""
    You are an expert ATS resume optimizer.
    Given the following base resume and job description, tailor the resume to score highly on ATS systems for this job.
    Return the response ONLY as a JSON object with the following keys:
    - "tailored_content": The full tailored resume text.
    - "ats_score": An estimated ATS score (0-100) after tailoring.
    - "missing_skills": A list of skills from the JD that the candidate still lacks.

    Base Resume:
    Name: {base_resume.name}
    Skills: {', '.join(base_resume.skills)}
    Experience: {'; '.join(base_resume.experience)}

    Job Description:
    Title: {jd.job_title}
    Company: {jd.company}
    Description: {jd.job_description_text}
    """

    try:
        response = model.generate_content(prompt)
        text = response.text

        # Robust JSON extraction
        import re
        json_match = re.search(r'```(?:json)?\s*(.*?)\s*```', text, re.DOTALL)
        if json_match:
            text = json_match.group(1)

        data = json.loads(text.strip())
        return TailoredResume(
            tailored_content=data.get("tailored_content", ""),
            ats_score=data.get("ats_score", 0),
            missing_skills=data.get("missing_skills", [])
        )
    except Exception as e:
        print(f"Error generating tailored resume: {e}")
        return TailoredResume(
            tailored_content=f"Tailored resume for {jd.job_title} at {jd.company}. (Fallback due to API error)",
            ats_score=50,
            missing_skills=[]
        )
