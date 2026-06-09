import urllib.request
import json
import time

BASE_URL = "http://localhost:8000"

def test_tailor():
    print("Testing /tailor endpoint...")
    url = f"{BASE_URL}/tailor"

    payload = {
        "base_resume": {
            "name": "Jane Smith",
            "experience": [
                "Software Developer Intern at TechStart (May 2023 - Aug 2023): Developed REST APIs using Python and Flask.",
                "Freelance Web Developer (Jan 2022 - Present): Built responsive frontend websites using HTML, CSS, and basic JavaScript."
            ],
            "skills": ["Python", "Flask", "HTML", "CSS", "JavaScript", "Git"],
            "education": ["B.S. in Computer Science, University of Technology (Expected May 2024)"]
        },
        "job_description": {
            "job_title": "Junior Python Developer",
            "company": "InnovateCorp",
            "job_description_text": "We are looking for a Junior Python Developer to join our backend team. The ideal candidate should have experience with Python web frameworks like Django or FastAPI, RESTful API design, and version control using Git. Experience with database systems (SQL) is a plus.",
            "required_skills": ["Python", "Django", "FastAPI", "REST APIs", "Git", "SQL"]
        }
    }

    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print("Response from /tailor:")
            print(json.dumps(result, indent=2))
            return result
    except Exception as e:
        print(f"Error calling /tailor: {e}")

def test_search():
    print("\nTesting /search endpoint...")
    url = f"{BASE_URL}/search"

    payload = {
        "job_title": "Junior Python Developer"
    }

    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print("Response from /search:")
            print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error calling /search: {e}")

if __name__ == "__main__":
    # Wait a moment to ensure server is running
    time.sleep(1)

    tailored_resume = test_tailor()

    # Optional: Wait slightly before next request
    time.sleep(2)

    test_search()
