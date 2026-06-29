import streamlit as st
import json, re
from utils.gemini_client import ask_gemini
from utils.database import save_interview_session
from data.role_requirements import ROLES

GEN_SYSTEM = """You are a senior interviewer at a top tech company.
Generate realistic interview questions for a given role and type.
Return ONLY valid JSON:
{
  "questions": [
    {"id": 1, "question": "<question>", "hint": "<what a great answer covers>"},
    ...
  ]
}
No markdown, no explanation."""

EVAL_SYSTEM = """You are an expert interview coach.
Evaluate the candidate's answer to an interview question.
Return ONLY valid JSON:
{
  "score": <integer 1-10>,
  "strengths": ["<point>", ...],
  "improvements": ["<point>", ...],
  "sample_answer": "<a strong model answer in 3-4 sentences>"
}
No markdown, no explanation."""


def _parse(text):
    try:
        return json.loads(re.sub(r"```(?:json)?|```", "", text).strip())
    except Exception:
        return None


def show():
    st.markdown("## 🎤 Interview Agent")
    st.markdown("<p style='color:#9090b0'>Generate interview questions and get AI feedback on your answers.</p>",
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        role = st.selectbox("Target Role", list(ROLES.keys()))
    with col2:
        q_type = st.selectbox("Question Type", ["HR / Behavioral", "Technical", "Project / Portfolio"])

    count = st.slider("Number of Questions", 3, 10, 5)

    if st.button("🎲 Generate Questions"):
        prompt = (
            f"ROLE: {role}\n"
            f"QUESTION TYPE: {q_type}\n"
            f"COUNT: {count}\n"
            "Generate realistic, role-specific interview questions."
        )
        with st.spinner("Generating questions…"):
            raw = ask_gemini(prompt, system=GEN_SYSTEM)
            result = _parse(raw)

        if not result:
            st.error("Could not generate questions. Try again.")
            return

        questions = result.get("questions", [])
        save_interview_session(role, questions)
        st.session_state["interview_questions"] = questions
        st.session_state["interview_role"] = role

    questions = st.session_state.get("interview_questions", [])

    if not questions:
        st.info("Set your preferences and click **Generate Questions** to start.")
        return

    st.markdown(f"### 📋 {len(questions)} Questions — {st.session_state.get('interview_role','')}")

    for q in questions:
        qid = q.get("id", 0)
        question_text = q.get("question", "")
        hint = q.get("hint", "")

        with st.expander(f"Q{qid}. {question_text}", expanded=False):
            st.markdown(f"<small style='color:#9090b0'>💡 Hint: {hint}</small>", unsafe_allow_html=True)

            ans_key = f"answer_{qid}"
            answer = st.text_area("Your Answer", key=ans_key, height=120,
                                  placeholder="Type your answer here…")

            if st.button(f"📊 Evaluate Answer", key=f"eval_{qid}"):
                if not answer.strip():
                    st.warning("Write an answer first.")
                    continue

                eval_prompt = (
                    f"QUESTION: {question_text}\n"
                    f"CANDIDATE ANSWER: {answer}"
                )
                with st.spinner("Evaluating…"):
                    raw_eval = ask_gemini(eval_prompt, system=EVAL_SYSTEM)
                    eval_result = _parse(raw_eval)

                if not eval_result:
                    st.error("Could not evaluate. Try again.")
                    continue

                score = eval_result.get("score", 0)
                score_color = "#4ade80" if score >= 8 else "#fbbf24" if score >= 5 else "#f87171"

                st.markdown(f"""
                <div style="background:#1a1a2e; border:1px solid {score_color};
                            border-radius:8px; padding:1rem; margin-top:0.5rem;">
                    <span style="color:{score_color}; font-size:1.8rem; font-weight:700;">{score}/10</span>
                </div>
                """, unsafe_allow_html=True)

                ec1, ec2 = st.columns(2)
                with ec1:
                    st.markdown("**✅ Strengths**")
                    for s in eval_result.get("strengths", []):
                        st.markdown(f"• {s}")
                with ec2:
                    st.markdown("**💡 Improve**")
                    for i in eval_result.get("improvements", []):
                        st.markdown(f"• {i}")

                if eval_result.get("sample_answer"):
                    st.markdown(f"""
                    <div style="background:#0f2a1a; border-left:3px solid #4ade80;
                                padding:0.75rem 1rem; border-radius:0 8px 8px 0; margin-top:0.5rem;">
                        <strong style="color:#4ade80">Model Answer:</strong>
                        <p style="color:#ccc; margin:0.3rem 0 0">{eval_result['sample_answer']}</p>
                    </div>
                    """, unsafe_allow_html=True)
