import streamlit as st
import json, re
from utils.gemini_client import ask_gemini
from utils.database import save_roadmap
from data.role_requirements import ROLES

SYSTEM = """You are an expert learning coach building personalized study plans.
Given a target role and missing skills, generate a 4-week roadmap.
Return ONLY valid JSON:
{
  "weeks": [
    {
      "week": 1,
      "theme": "<week theme>",
      "topics": ["<topic>", ...],
      "resources": ["<free resource name/link>", ...],
      "project": "<mini project idea>",
      "hours": <estimated hours per week>
    }
  ],
  "final_project": "<capstone project idea>",
  "certifications": ["<free/cheap cert>", ...]
}
No markdown, no explanation."""


def _parse_json(text):
    try:
        return json.loads(re.sub(r"```(?:json)?|```", "", text).strip())
    except Exception:
        return None


WEEK_COLORS = ["#6c63ff", "#a78bfa", "#60a5fa", "#4ade80"]


def show():
    st.markdown("## 🗺️ Learning Roadmap Generator")
    st.markdown("<p style='color:#9090b0'>Tell us your role and weak areas — get a structured 4-week plan.</p>",
                unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])
    with col1:
        role = st.selectbox("Target Role", list(ROLES.keys()))
    with col2:
        req = ROLES[role]
        all_skills = req["core_skills"] + req["tools"] + req["concepts"]
        missing = st.multiselect("Skills to Learn", all_skills, default=all_skills[:4])

    experience = st.select_slider(
        "Your current level",
        ["Complete Beginner", "Some Basics", "Intermediate", "Advanced"]
    )

    if st.button("🗺️ Generate Roadmap") and missing:
        prompt = (
            f"TARGET ROLE: {role}\n"
            f"MISSING SKILLS: {', '.join(missing)}\n"
            f"EXPERIENCE LEVEL: {experience}\n"
            "Create a practical, beginner-friendly 4-week roadmap with free resources."
        )
        with st.spinner("Building your personalized roadmap…"):
            raw = ask_gemini(prompt, system=SYSTEM)
            result = _parse_json(raw)

        if not result:
            st.error("Could not parse roadmap. Try again.")
            return

        save_roadmap(role, result)

        st.markdown("### 📅 Your 4-Week Plan")

        for w in result.get("weeks", []):
            wn = w.get("week", 1)
            color = WEEK_COLORS[(wn - 1) % 4]

            with st.expander(f"Week {wn}: {w.get('theme', '')}", expanded=(wn == 1)):
                c1, c2 = st.columns([2, 1])

                with c1:
                    st.markdown("**📚 Topics**")
                    for t in w.get("topics", []):
                        st.markdown(f"• {t}")
                    st.markdown(f"**🛠️ Mini Project:** _{w.get('project', '')}_")

                with c2:
                    st.markdown("**🔗 Resources**")
                    for r in w.get("resources", []):
                        st.markdown(f"• {r}")
                    hrs = w.get("hours", 10)
                    st.markdown(f"""
                    <div style="background:#1a1a2e; border:1px solid {color};
                                border-radius:8px; padding:0.5rem; text-align:center; margin-top:0.5rem;">
                        <span style="color:{color}; font-weight:700; font-size:1.4rem;">{hrs}h</span>
                        <div style="color:#9090b0; font-size:0.8rem;">/ week</div>
                    </div>
                    """, unsafe_allow_html=True)

        if result.get("final_project"):
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,#1a1a2e,#16213e); border:1px solid #6c63ff;
                        border-radius:12px; padding:1.5rem; margin-top:1rem;">
                <h3 style="color:#a78bfa; margin:0 0 0.5rem">🏆 Capstone Project</h3>
                <p style="color:#ccc; margin:0">{result['final_project']}</p>
            </div>
            """, unsafe_allow_html=True)

        if result.get("certifications"):
            st.markdown("### 🎓 Recommended Certifications")
            for cert in result["certifications"]:
                st.markdown(f'<span class="skill-chip chip-yellow">📜 {cert}</span>', unsafe_allow_html=True)
