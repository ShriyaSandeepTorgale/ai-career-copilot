# 🚀 AI Career Copilot — Your Intelligent Career Acceleration Platform

<p align="center">
  <img src="https://img.shields.io/badge/Built%20With-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI%20Powered-Groq%20LLaMA%203.3-00A67E?style=for-the-badge&logo=meta&logoColor=white"/>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Hackathon-FlowZint%202026-blueviolet?style=for-the-badge"/>
</p>

<p align="center">
  <b>CareerForge AI</b> is an end-to-end AI-powered career guidance platform that helps students and fresh graduates bridge the gap between where they are and where they want to be — from resume to offer letter.
</p>

---

## 🎯 Problem Statement

Students and fresh graduates face a fragmented career preparation journey — scattered resources for resume building, skill development, interview prep, and job searching. There is no single intelligent platform that personalizes this entire journey for each individual.

**CareerForge AI solves this by bringing everything into one seamless, AI-driven experience.**

---

## ✨ Features

| Module | Description |
|--------|-------------|
| 📄 **Resume Analyzer** | Upload your resume and get instant AI feedback on structure, content, ATS compatibility, and improvement suggestions |
| 🔍 **Skill Gap Analyzer** | Enter your target role and get a detailed breakdown of skills you have vs. skills you need |
| 🗺️ **Learning Roadmap Generator** | Get a personalized, week-by-week learning roadmap with curated resources tailored to your career goal |
| 🎤 **Interview Agent** | Practice with AI-generated interview questions (Technical / HR / Behavioral) and receive detailed feedback on your answers |
| 💼 **Internship Recommender** | Get matched with internship opportunities based on your skills, interests, and target role |

---

## 🖥️ Screenshots

>

### 🏠 Home
![Home](screenshots/home.png)

### 📄 Resume Analyzer
![Resume Analyzer](screenshots/resume_analyzer.png)

### 🔍 Resume Analyzer
![Resume Analyzer](screenshots/resume_analyzer_2.png)

### 🗺️ Learning Roadmap
![Learning Roadmap](screenshots/learning_roadmap.png)

### 🎤 Interview Agent
![Interview Agent](screenshots/interview_agent.png)

### 💼 Internship Recommender
![Internship Recommender](screenshots/internship_recommender.png)*

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.10+
- **AI Model:** LLaMA 3.3 70B Versatile via Groq API
- **Database:** SQLite
- **PDF Parsing:** PyMuPDF / pdfplumber
- **Environment Management:** python-dotenv

---

## 📁 Project Structure

```
ai-career-copilot/
│
├── app.py                  # Main Streamlit entry point
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── .gitignore              # Git ignore rules
│
├── pagesmod/               # App pages (Streamlit modules)
│   ├── home.py
│   ├── resume_analyzer.py
│   ├── skill_gap_analyzer.py
│   ├── learning_roadmap.py
│   ├── interview_agent.py
│   └── internship_recommender.py
│
├── utils/                  # Utility modules
│   ├── gemini_client.py    # Groq API client (ask_gemini wrapper)
│   ├── database.py         # SQLite database handler
│   └── pdf_parser.py       # Resume PDF parser
│
└── data/                   # Static data files
    └── role_requirements.py
```

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10 or higher
- A free [Groq API Key](https://console.groq.com)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/ShriyaSandeepTorgale/ai-career-copilot.git
cd ai-career-copilot
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up environment variables**

Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

**4. Run the application**
```bash
streamlit run app.py
```

**5. Open in browser**
```
http://localhost:8501
```

---

## 🔑 Getting Your Groq API Key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up / Sign in with Google
3. Navigate to **API Keys** → **Create API Key**
4. Copy the key and paste it in your `.env` file

---

## 🧠 How It Works

```
User Input (Resume / Role / Answer)
         ↓
   Streamlit Frontend
         ↓
   ask_gemini() wrapper
         ↓
   Groq API (LLaMA 3.3 70B)
         ↓
   AI Response (Feedback / Questions / Roadmap)
         ↓
   Rendered in Streamlit UI
```

---

## 🚀 Future Enhancements

- [ ] LinkedIn profile analyzer
- [ ] Real-time job scraping and matching
- [ ] Resume auto-builder from user profile
- [ ] Mock interview with voice input/output
- [ ] Progress tracker and career dashboard
- [ ] Multi-language support

---

## 👩‍💻 Author

**Shriya Sandeep Torgale**

[![GitHub](https://img.shields.io/badge/GitHub-ShriyaSandeepTorgale-181717?style=flat&logo=github)](https://github.com/ShriyaSandeepTorgale)

---

## 🏆 Hackathon

This project was built for the **FlowZint AI Hackathon 2026**.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<p align="center">Built with ❤️ by Shriya Sandeep Torgale</p>
