import streamlit as st
import json, re
from utils.gemini_client import ask_gemini
from data.role_requirements import ROLES

SYSTEM = """You are a career placement expert with deep knowledge of the tech job market.
Given a candidate's profile, recommend 5 suitable internship/entry-level roles.
Return ONLY valid JSON:
{
  "recommendations": [
    {
      "title": "<role title>",
      "company_type": "<startup/MNC/product/service>",
      "match_score": <integer 0-100>,
      "salary_range": "<range>",
      "required_skills": ["<skill>", ...],
      "your_skills_match": ["<skill>", ...],
      "skills_to_learn": ["<skill>", ...],
      "platforms": ["<job portal>", ...],
      "why_fit": "<1-sentence reason>"
    }
  ]
}
No markdown, no explanation."""


def _parse(text):
    try:
        return json.loads(re.sub(r"```(?:json)?|```", "", text).strip())
    except Exception:
        return None


def show():
    st.markdown("## 💼 Internship Recommender")
    st.markdown("<p style='color:#9090b0'>Tell us about yourself and get matched to the right roles.</p>",
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        target = st.selectbox("Preferred Domain", list(ROLES.keys()))
        experience = st.select_slider("Experience Level",
                                      ["Complete Beginner", "Some Basics", "Intermediate", "Advanced"])
    with col2:
        location = st.selectbox("Location Preference", ["India", "Remote", "US", "UK", "Germany", "Any"])
        degree = st.selectbox("Degree / Course",
                              ["B.Tech CSE", "B.Tech IT", "BCA", "MCA", "B.Sc CS", "MBA", "Other"])

    skills_input = st.text_input("Your Current Skills (comma-separated)",
                                 placeholder="Python, SQL, Pandas, Excel…")
    projects = st.text_area("Brief Project Description (optional)", height=80,
                            placeholder="e.g. Built a sentiment analyzer using BERT…")

    if st.button("🔍 Find Matching Roles") and skills_input.strip():
        req = ROLES[target]
        prompt = (
            f"CANDIDATE PROFILE:\n"
            f"- Degree: {degree}\n"
            f"- Experience: {experience}\n"
            f"- Location: {location}\n"
            f"- Skills: {skills_input}\n"
            f"- Projects: {projects or 'None'}\n"
            f"- Target domain: {target}\n"
            f"- Domain requirements: {', '.join(req['core_skills'] + req['tools'])}\n"
        )
        with st.spinner("Finding best matches…"):
            raw = ask_gemini(prompt, system=SYSTEM)
            result = _parse(raw)

        if not result:
            st.error("Could not generate recommendations. Try again.")
            return

        st.markdown("### 🎯 Top Role Matches")

        for rec in result.get("recommendations", []):
            score = rec.get("match_score", 0)
            color = "#4ade80" if score >= 75 else "#fbbf24" if score >= 50 else "#f87171"

            with st.container():
                st.markdown(f"""
                <div class="feature-card" style="border-color:{color}">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                        <div>
                            <h3 style="color:#a78bfa; margin:0">{rec.get('title','')}</h3>
                            <small style="color:#9090b0">{rec.get('company_type','')} · {rec.get('salary_range','')}</small>
                        </div>
                        <div style="text-align:right;">
                            <div style="color:{color}; font-size:2rem; font-weight:700;">{score}%</div>
                            <div style="color:#9090b0; font-size:0.75rem;">match</div>
                        </div>
                    </div>
                    <p style="color:#ccc; margin:0.5rem 0; font-size:0.9rem;">{rec.get('why_fit','')}</p>
                </div>
                """, unsafe_allow_html=True)

                c1, c2, c3 = st.columns(3)
                with c1:
                    st.markdown("**You have**")
                    for s in rec.get("your_skills_match", []):
                        st.markdown(f'<span class="skill-chip chip-green">{s}</span>', unsafe_allow_html=True)
                with c2:
                    st.markdown("**Need to learn**")
                    for s in rec.get("skills_to_learn", []):
                        st.markdown(f'<span class="skill-chip chip-red">{s}</span>', unsafe_allow_html=True)
                with c3:
                    st.markdown("**Apply on**")
                    for p in rec.get("platforms", []):
                        st.markdown(f'<span class="skill-chip chip-blue">🔗 {p}</span>', unsafe_allow_html=True)

                st.markdown("---")
