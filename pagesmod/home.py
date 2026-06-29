import streamlit as st


def show():
    st.markdown("""
    <div style="text-align:center; padding: 3rem 1rem 2rem;">
        <div style="font-size:4rem; margin-bottom:0.5rem;">🚀</div>
        <h1 style="font-size:2.8rem; background:linear-gradient(135deg,#6c63ff,#a78bfa,#60a5fa);
                   -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                   margin-bottom:0.5rem;">AI Career Copilot</h1>
        <p style="color:#9090b0; font-size:1.15rem; max-width:520px; margin:0 auto 2rem;">
            Your personal AI assistant for internship prep — from resume to offer letter.
        </p>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    features = [
        ("📄", "Resume Analyzer",        "Get your ATS score, missing sections & actionable improvements."),
        ("🎯", "Skill Gap Analyzer",      "See exactly which skills you're missing for your target role."),
        ("🗺️", "Learning Roadmap",         "A week-by-week plan to close your skill gaps fast."),
        ("🎤", "Interview Agent",          "Practice HR, technical & project questions with AI feedback."),
        ("💼", "Internship Recommender",  "Discover roles that match your current profile & salary range."),
        ("💾", "History Saved",            "All analyses stored locally — revisit any session anytime."),
    ]

    for i, (icon, title, desc) in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="feature-card">
                <div style="font-size:2rem; margin-bottom:0.5rem;">{icon}</div>
                <h3 style="color:#a78bfa; margin:0 0 0.4rem;">{title}</h3>
                <p style="color:#9090b0; font-size:0.9rem; margin:0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="text-align:center; color:#666; font-size:0.85rem;">
        Built with ❤️ · Gemini 1.5 Flash · Streamlit · SQLite
    </div>
    """, unsafe_allow_html=True)