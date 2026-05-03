# 🚀 Fresher Visibility & Automation Agent

> AI-Powered Profile Optimization + Job Application Automation for Entry-Level Candidates

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18+-61DAFB?style=flat-square&logo=react&logoColor=black)](https://reactjs.org)
[![Playwright](https://img.shields.io/badge/Playwright-1.40+-45ba4b?style=flat-square&logo=playwright&logoColor=white)](https://playwright.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

---

## 🎯 What This Does

A full-stack automation agent built specifically for **freshers and entry-level candidates** to:

| Feature | Description |
|--------|-------------|
| 🔍 **SEO Optimization** | Generate platform-specific, keyword-rich profiles for LinkedIn, Naukri & Indeed |
| 📄 **Resume Generator** | Create ATS-optimized resumes tailored to specific job descriptions (target: 80–100/100) |
| 🤖 **Application Bot** | Automate LinkedIn Easy Apply, Naukri daily refresh, and Indeed form-filling |
| 📊 **Analytics** | Track applications, conversion rates, and platform performance |
| 🔐 **Secure Vault** | Store platform credentials using AES-128 encryption |
| ✅ **Human-in-the-loop** | React dashboard to review and approve AI suggestions before applying |

---

## 🧠 Fresher-Specific Intelligence

This system solves the core fresher problem: **ATS systems are built for experienced candidates**.

```
Academic Project  ──►  Work Experience Entry
   "Built ML model"     "Engineered ML pipeline achieving 87% accuracy
                         on 500+ records using Python & scikit-learn"

Education        ──►  SEO-Boosted Coursework
   "MCA - UPES"         "Relevant Coursework: Machine Learning, Deep Learning,
                         Database Systems, Web Development"

No Experience    ──►  Potential Keywords
   (gap)               "Fast Learner | AWS Certified | Top 10% of Batch |
                         Problem Solver | Self-Motivated"
```

---

## 📁 Project Structure

```
automation-agent-/
│
├── backend/                        # Python backend (FastAPI)
│   ├── config.py                   # Data models & keyword database (Pydantic)
│   ├── seo_engine.py               # SEO optimization & keyword analysis
│   ├── credential_vault.py         # Encrypted credential storage (AES-128)
│   ├── profile_sync_agent.py       # Master orchestrator
│   ├── playwright_bot.py           # LinkedIn / Naukri / Indeed automation
│   ├── api_server.py               # FastAPI REST server (20+ endpoints)
│   └── requirements.txt            # Python dependencies
│
├── frontend/                       # React frontend
│   ├── src/
│   │   ├── Dashboard.jsx           # Main dashboard (5 tabs)
│   │   ├── Dashboard.css           # Responsive styling
│   │   └── App.js                  # React entry point
│   └── package.json
│
├── docs/
│   ├── SETUP_GUIDE.md              # Detailed setup & usage guide
│   └── example_profile.json        # Example student profile (use as template)
│
├── scripts/
│   └── setup.sh                    # One-command automated setup
│
├── .env.example                    # Environment variable template
├── .gitignore
└── README.md
```

---

## ⚡ Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/07Jatin/automation-agent-.git
cd automation-agent-
```

### 2. Run Automated Setup

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

This will:
- Create a Python virtual environment
- Install all backend dependencies
- Download Playwright browsers
- Generate your encryption key
- Create your `.env` file
- Set up storage directories

### 3. Start the Backend

```bash
source venv/bin/activate          # Windows: venv\Scripts\activate
cd backend
python api_server.py
# → API running at http://localhost:8000
# → Docs at http://localhost:8000/docs
```

### 4. Start the Frontend

```bash
# In a new terminal
cd frontend
npm install
npm start
# → Dashboard at http://localhost:3000
```

### 5. Load Your Profile

- Open `docs/example_profile.json`
- Replace the data with your own
- Go to `http://localhost:3000` → **Profile tab** → **Load Profile**

---

## 🔧 Core Modules

### `ProfileSyncAgent` — Master Orchestrator

```python
from backend.profile_sync_agent import ProfileSyncAgent

agent = ProfileSyncAgent()
agent.load_profile("docs/example_profile.json")

# Optimize for LinkedIn
opt = agent.optimize_profile_for_platform("linkedin")
print(f"SEO Score: {opt.seo_score}/100")
print(f"Headline: {opt.headline.headline}")

# Generate tailored resume
from backend.config import JobDescription
jd = JobDescription(
    job_title="Full Stack Developer",
    company="TechCorp",
    required_skills=["React", "Node.js", "MongoDB"],
    job_description_text="We are looking for..."
)
resume = agent.generate_tailored_resume(jd)
print(f"ATS Score: {resume.ats_score}/100")
print(f"Missing Skills: {resume.missing_skills}")
```

### `SEOEngine` — Keyword Optimization

```python
from backend.seo_engine import SEOEngine
from backend.config import TechDomain

seo = SEOEngine()

# Generate 3 headline variants
headlines = seo.generate_headline_variants(profile, [TechDomain.FULL_STACK])
# → "Aspiring Full Stack Dev | React & Node.js | AWS Certified | UPES '24"
# → "Full Stack Developer (React, Node.js, MongoDB) | Fast Learner"
# → "AWS Cloud Practitioner | Full Stack Dev | React & Node.js"

# Calculate SEO score
score, recommendations = seo.calculate_seo_score(profile)
print(f"Score: {score}/100")
```

### `PlaywrightBot` — Application Automation

```python
import asyncio
from backend.playwright_bot import PlaywrightBotContext

async def apply():
    async with PlaywrightBotContext(headless=True) as bot:
        # LinkedIn Easy Apply
        result = await bot.linkedin_easy_apply(
            credentials={"username": "...", "password": "..."},
            job_url="https://linkedin.com/jobs/view/...",
            custom_answers={"years_experience": "0-1 years"}
        )

        # Naukri Daily Refresh
        result = await bot.naukri_daily_refresh(credentials, update_plan)

asyncio.run(apply())
```

### `CredentialVault` — Encrypted Storage

```python
from backend.credential_vault import CredentialVault

vault = CredentialVault()
vault.save_credentials("linkedin", {"username": "...", "password": "..."})
creds = vault.get_credentials("linkedin")   # AES-128 decrypted
```

---

## 🖥️ Dashboard Tabs

| Tab | Features |
|-----|----------|
| 👤 **Profile** | Load JSON profile, edit headline/about, view summary |
| ⚡ **Optimization** | Platform-specific SEO scoring, headline variants, skill suggestions |
| 📄 **Resume** | Paste JD → get ATS score + tailored resume download |
| 🤖 **Automation** | Start Naukri refresh, LinkedIn Easy Apply, scheduling |
| 📈 **Analytics** | Applications by platform, status, conversion rate |

---

## 🔌 API Reference (20+ Endpoints)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/profile/load` | Upload profile JSON |
| `GET` | `/api/profile/current` | Get loaded profile |
| `POST` | `/api/optimize/{platform}` | Get optimization for LinkedIn/Naukri/Indeed |
| `POST` | `/api/optimize/{platform}/approve` | Approve & apply changes |
| `POST` | `/api/resume/generate` | Generate tailored resume |
| `POST` | `/api/jd/analyze` | Analyze JD vs profile match |
| `POST` | `/api/automation/naukri/refresh` | Trigger Naukri daily refresh |
| `POST` | `/api/automation/linkedin/apply` | Schedule LinkedIn Easy Apply |
| `POST` | `/api/applications/log` | Log application |
| `GET` | `/api/applications/stats` | Get statistics |
| `POST` | `/api/credentials/save` | Save encrypted credentials |

Full interactive docs → `http://localhost:8000/docs`

---

## 🔐 Security

- **Encryption**: Fernet (AES-128-CBC) via Python `cryptography` library
- **Key Derivation**: PBKDF2-HMAC-SHA256 with 100,000 iterations
- **Storage**: `.credentials/secure_vault.json` with `chmod 600`
- **Secrets**: Never logged, never exposed in API responses
- **Git Safety**: `.env` and `.credentials/` are in `.gitignore`

---

## 🧪 Fresher Keyword Database

Built-in curated keywords for **4 tech domains**:

```
Full Stack    → React, Node.js, Docker, PostgreSQL, TypeScript, AWS...
Data Science  → Python, Pandas, TensorFlow, SQL, Tableau, XGBoost...
AI/ML         → PyTorch, Hugging Face, LLM, RAG, Prompt Engineering...
DevOps        → Kubernetes, Terraform, CI/CD, Ansible, Prometheus...

Potential Keywords (fresher-specific):
→ Fast Learner, Problem Solver, AWS Certified, Top 10% of Batch,
  Self-Motivated, Agile Methodologies, CI/CD Pipeline
```

---

## 📊 Performance Benchmarks

| Operation | Time |
|-----------|------|
| Profile Optimization | < 1 second |
| Resume Generation | < 2 seconds |
| LinkedIn Easy Apply | 5–10 seconds/job |
| Naukri Daily Refresh | 3–5 seconds |
| Batch Apply (5 jobs) | ~30 seconds (concurrent) |

---

## 🗺️ Roadmap

- [ ] Gemini 2.5 Flash integration for advanced JD rewriting
- [ ] PostgreSQL backend for multi-user support
- [ ] Mock interview prep module
- [ ] Glassdoor salary integration
- [ ] Docker containerization
- [ ] GitHub Actions CI/CD pipeline
- [ ] Mobile app (React Native)

---

## 👨‍💻 Author

**Jatin Kumar**
- 🎓 MCA (Data Science & AI) — UPES, Dehradun
- 💼 Frontend Developer — Mercury AI
- 🐙 GitHub: [@07Jatin](https://github.com/07Jatin)
- 💼 LinkedIn: [linkedin.com/in/jatin-kumar-ab1b4a318](https://linkedin.com/in/jatin-kumar-ab1b4a318)
- 📧 kumarjatin5499@gmail.com

---

## 📄 License

MIT License — free for personal and commercial use.

---

> Built to help freshers compete on equal footing with experienced candidates. 🎯
