import streamlit as st
import json, re
from utils.gemini_client import ask_gemini
from utils.database import save_skill_gap
from data.role_requirements import ROLES

SYSTEM = """You are a senior tech recruiter and career advisor.
Given a resume text and a target role, analyze the skill gap.
Return ONLY valid JSON with this structure:
{
  "current_skills": ["<skill>", ...],
  "missing_skills": ["<skill>", ...],
  "partial_skills": ["<skill: reason>", ...],
  "match_percentage": <integer 0-100>,
  "top_advice": "<2-sentence personalized advice>"
}
No markdown, no explanation."""


def _parse_json(text):
    try:
        return json.loads(re.sub(r"```(?:json)?|```", "", text).strip())
    except Exception:
        return None


def show():
    st.markdown("## 🎯 Skill Gap Analyzer")
    st.markdown("<p style='color:#9090b0'>Paste your resume, pick a role — see what you have and what you need.</p>",
                unsafe_allow_html=True)

    role = st.selectbox("Target Role", list(ROLES.keys()))
    resume_text = st.text_area("Paste Resume Text", height=220,
                               placeholder="Copy-paste your resume here…")

    req = ROLES[role]
    with st.expander(f"📋 {role} — Required Skills", expanded=False):
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("**Core Skills**")
            for s in req["core_skills"]:
                st.markdown(f'<span class="skill-chip chip-blue">{s}</span>', unsafe_allow_html=True)
        with c2:
            st.markdown("**Tools**")
            for s in req["tools"]:
                st.markdown(f'<span class="skill-chip chip-yellow">{s}</span>', unsafe_allow_html=True)
        with c3:
            st.markdown("**Concepts**")
            for s in req["concepts"]:
                st.markdown(f'<span class="skill-chip chip-blue">{s}</span>', unsafe_allow_html=True)

    if st.button("🔍 Analyze Skill Gap") and resume_text.strip():
        all_skills = req["core_skills"] + req["tools"] + req["concepts"]
        prompt = (
            f"TARGET ROLE: {role}\n"
            f"REQUIRED SKILLS: {', '.join(all_skills)}\n\n"
            f"RESUME TEXT:\n{resume_text}"
        )
        with st.spinner("Analyzing…"):
            raw = ask_gemini(prompt, system=SYSTEM)
            result = _parse_json(raw)

        if not result:
            st.error("Could not parse response. Try again.")
            return

        save_skill_gap(role, result)

        # Match score
        match = result.get("match_percentage", 0)
        color = "#4ade80" if match >= 70 else "#fbbf24" if match >= 40 else "#f87171"
        st.markdown(f"""
        <div style="text-align:center; padding:1.5rem; background:#1a1a2e;
                    border:1px solid {color}; border-radius:12px; margin:1rem 0;">
            <div style="font-size:3rem; font-weight:700; color:{color};">{match}%</div>
            <div style="color:#9090b0;">Role Match</div>
            <div style="color:#ccc; margin-top:0.5rem; font-size:0.9rem;">{result.get('top_advice','')}</div>
        </div>
        """, unsafe_allow_html=True)
        st.progress(match / 100)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### ✅ Current Skills")
            for s in result.get("current_skills", []):
                st.markdown(f'<span class="skill-chip chip-green">✓ {s}</span>', unsafe_allow_html=True)

        with col2:
            st.markdown("### ❌ Missing Skills")
            for s in result.get("missing_skills", []):
                st.markdown(f'<span class="skill-chip chip-red">✗ {s}</span>', unsafe_allow_html=True)

        if result.get("partial_skills"):
            st.markdown("### 🔶 Partially Covered")
            for s in result["partial_skills"]:
                st.markdown(f'<span class="skill-chip chip-yellow">~ {s}</span>', unsafe_allow_html=True)
