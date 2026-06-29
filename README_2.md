# 🚀 AI Internship & Career Copilot

> Your personal AI assistant for internship prep — from resume to offer letter.

Built with **Streamlit + Gemini AI + SQLite**, this project demonstrates real-world Agentic AI concepts and makes a strong portfolio piece for tech internship applications.

---

## ✨ Features

| Feature | What it does |
|---|---|
| 📄 **Resume Analyzer** | Upload a PDF → get ATS score, missing sections, keyword gaps & improvements |
| 🎯 **Skill Gap Analyzer** | Compare your skills vs. a target role (Data Analyst, AIML Engineer, etc.) |
| 🗺️ **Learning Roadmap** | AI-generated week-by-week plan to close your skill gaps |
| 🎤 **Interview Agent** | Generate HR / Technical / Project questions + evaluate your answers |
| 💼 **Internship Recommender** | Get matched to roles with salary ranges and job portals |
| 💾 **SQLite History** | All analyses saved locally — revisit without re-running AI |

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **AI:** Google Gemini 1.5 Flash
- **Backend:** Python 3.10+
- **Database:** SQLite (via Python's built-in `sqlite3`)
- **PDF Parsing:** PyPDF2

---

## ⚡ Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/ai-career-copilot.git
cd ai-career-copilot
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API key

**Option A — `.env` file (local dev):**
```bash
cp .env.example .env
# Edit .env and paste your key
```

**Option B — Streamlit secrets (recommended for deployment):**
```bash
mkdir -p .streamlit
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit .streamlit/secrets.toml and paste your key
```

> Get your free Gemini API key at [aistudio.google.com](https://aistudio.google.com)

### 5. Run the app
```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
ai-career-copilot/
├── app.py                      # Main entry point & navigation
├── requirements.txt
├── .env.example
├── .gitignore
│
├── pages/                      # One file per feature
│   ├── home.py
│   ├── resume_analyzer.py
│   ├── skill_gap.py
│   ├── roadmap.py
│   ├── interview_agent.py
│   └── internship.py
│
├── utils/                      # Shared helpers
│   ├── gemini_client.py        # Gemini API wrapper
│   ├── pdf_parser.py           # PDF text extraction
│   └── database.py             # SQLite CRUD
│
├── data/
│   └── role_requirements.py   # Skills per role
│
└── .streamlit/
    └── secrets.toml.example
```

---

## 🚀 Deploy to Streamlit Cloud (Free)

1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo → select `app.py`
4. Add `GEMINI_API_KEY` under **Settings → Secrets**
5. Deploy!

---

## 🗺️ Roadmap (Enhancements)

- [ ] LangChain agent with memory for multi-turn interview practice
- [ ] Job scraping from LinkedIn / Naukri
- [ ] PDF export of roadmap & analysis
- [ ] User authentication
- [ ] Streamlit Cloud deployment CI/CD

---

## 📸 Screenshots

> Add screenshots here after running the app.

---

## 🤝 Contributing

PRs welcome! Open an issue first to discuss changes.

---

## 📜 License

MIT License — free to use and modify.
