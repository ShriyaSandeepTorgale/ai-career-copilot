import streamlit as st

st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0f1a 0%, #1a1a2e 100%);
        border-right: 1px solid #2d2d4e;
    }

    section[data-testid="stSidebar"] * {
        color: #e0e0f0 !important;
    }

    /* Main background */
    .stApp {
        background: #0a0a14;
        color: #e0e0f0;
    }

    /* Cards */
    .feature-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #2d2d4e;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: border-color 0.2s;
    }

    .feature-card:hover {
        border-color: #6c63ff;
    }

    /* Metric chips */
    .skill-chip {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-family: 'JetBrains Mono', monospace;
        margin: 3px;
    }

    .chip-green  { background: #1a3a2a; color: #4ade80; border: 1px solid #4ade80; }
    .chip-red    { background: #3a1a1a; color: #f87171; border: 1px solid #f87171; }
    .chip-yellow { background: #3a3a1a; color: #fbbf24; border: 1px solid #fbbf24; }
    .chip-blue   { background: #1a2a3a; color: #60a5fa; border: 1px solid #60a5fa; }

    /* Progress bar override */
    .stProgress > div > div { background: #6c63ff; }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #6c63ff, #a78bfa);
        color: white;
        border: none;
        border-radius: 8px;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600;
        padding: 0.5rem 1.5rem;
        transition: opacity 0.2s;
    }

    .stButton > button:hover { opacity: 0.85; }

    /* Section headers */
    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: #1a1a2e;
        border-radius: 8px;
    }

    /* Input fields */
    .stTextInput input, .stSelectbox select, .stTextArea textarea {
        background: #1a1a2e !important;
        color: #e0e0f0 !important;
        border: 1px solid #2d2d4e !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar navigation ──────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🚀 AI Career Copilot")
    st.markdown("---")

    page = st.radio(
        "Navigate",
        [
            "🏠  Home",
            "📄  Resume Analyzer",
            "🎯  Skill Gap Analyzer",
            "🗺️  Learning Roadmap",
            "🎤  Interview Agent",
            "💼  Internship Recommender",
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown(
        "<small style='color:#666'>Powered by Gemini AI · Built for learners</small>",
        unsafe_allow_html=True
    )

# ── Page routing ─────────────────────────────────────────────────
if page == "🏠  Home":
    from pagesmod import home
    home.show()

elif page == "📄  Resume Analyzer":
    from pagesmod import resume_analyzer
    resume_analyzer.show()

elif page == "🎯  Skill Gap Analyzer":
    from pagesmod import skill_gap
    skill_gap.show()

elif page == "🗺️  Learning Roadmap":
    from pagesmod import roadmap
    roadmap.show()

elif page == "🎤  Interview Agent":
    from pagesmod import interview_agent
    interview_agent.show()

elif page == "💼  Internship Recommender":
    from pagesmod import internship
    internship.show()
