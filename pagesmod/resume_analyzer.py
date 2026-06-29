import streamlit as st
import json
import re
from utils.pdf_parser import extract_text_from_pdf
from utils.gemini_client import ask_gemini
from utils.database import save_resume_analysis

SYSTEM = """You are an expert ATS resume reviewer and career coach.
Analyze the resume text provided and return ONLY a valid JSON object with this exact structure:
{
  "ats_score": <integer 0-100>,
  "summary": "<2-sentence overall assessment>",
  "strong_sections": ["<section>", ...],
  "missing_sections": ["<section>", ...],
  "weak_points": ["<point>", ...],
  "improvements": ["<specific actionable suggestion>", ...],
  "keywords_found": ["<keyword>", ...],
  "keywords_missing": ["<keyword>", ...]
}
Return ONLY the JSON. No markdown, no explanation."""


def _parse_json(text: str) -> dict | None:
    try:
        cleaned = re.sub(r"```(?:json)?|```", "", text).strip()
        return json.loads(cleaned)
    except Exception:
        return None


def show():
    st.markdown("## 📄 Resume Analyzer")
    st.markdown("<p style='color:#9090b0'>Upload your resume to get an ATS score, gap analysis, and actionable fixes.</p>",
                unsafe_allow_html=True)

    uploaded = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if not uploaded:
        st.info("👆 Upload a PDF resume to get started.")
        return

    with st.spinner("Extracting text from PDF…"):
        resume_text = extract_text_from_pdf(uploaded)

    if len(resume_text) < 100:
        st.error("Could not extract enough text. Try a text-based (non-scanned) PDF.")
        return

    with st.expander("📝 Extracted Resume Text", expanded=False):
        st.text_area("", resume_text, height=250, label_visibility="collapsed")

    if st.button("🔍 Analyze Resume"):
        with st.spinner("Analyzing with Gemini AI…"):
            raw = ask_gemini(f"RESUME TEXT:\n{resume_text}", system=SYSTEM)
            result = _parse_json(raw)

        if not result:
            st.error("Could not parse AI response. Try again.")
            st.code(raw)
            return

        save_resume_analysis(uploaded.name, result.get("ats_score", 0), result)

        # ── ATS Score ──────────────────────────────────────────
        score = result.get("ats_score", 0)
        color = "#4ade80" if score >= 75 else "#fbbf24" if score >= 50 else "#f87171"

        st.markdown(f"""
        <div style="text-align:center; padding:2rem; background:#1a1a2e;
                    border-radius:12px; border:1px solid {color}; margin-bottom:1.5rem;">
            <div style="font-size:4rem; font-weight:700; color:{color};">{score}</div>
            <div style="color:#9090b0; font-size:1rem;">ATS Score / 100</div>
            <div style="color:#ccc; margin-top:0.5rem; font-size:0.95rem;">{result.get('summary','')}</div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(score / 100)

        # ── Grid layout ────────────────────────────────────────
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ✅ Strong Sections")
            for s in result.get("strong_sections", []):
                st.markdown(f'<span class="skill-chip chip-green">✓ {s}</span>', unsafe_allow_html=True)

            st.markdown("### ❌ Missing Sections")
            for s in result.get("missing_sections", []):
                st.markdown(f'<span class="skill-chip chip-red">✗ {s}</span>', unsafe_allow_html=True)

        with col2:
            st.markdown("### ⚠️ Weak Points")
            for w in result.get("weak_points", []):
                st.markdown(f"• {w}")

            st.markdown("### 🔑 Keywords Found")
            for k in result.get("keywords_found", [])[:8]:
                st.markdown(f'<span class="skill-chip chip-blue">{k}</span>', unsafe_allow_html=True)

        st.markdown("### 💡 Suggested Improvements")
        for i, tip in enumerate(result.get("improvements", []), 1):
            st.markdown(f"""
            <div style="background:#1a1a2e; border-left:3px solid #6c63ff;
                        padding:0.75rem 1rem; border-radius:0 8px 8px 0; margin-bottom:0.5rem;">
                <strong style="color:#a78bfa">#{i}</strong> {tip}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 🔍 Keywords to Add")
        for k in result.get("keywords_missing", []):
            st.markdown(f'<span class="skill-chip chip-yellow">{k}</span>', unsafe_allow_html=True)
