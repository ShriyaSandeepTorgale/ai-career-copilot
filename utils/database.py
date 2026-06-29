"""
SQLite helpers – stores resume analyses, skill gaps, and roadmaps
so users can revisit previous results without re-running the AI.
"""

import sqlite3
import json
from datetime import datetime

DB_PATH = "career_copilot.db"


def _conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    """Create tables if they don't exist."""
    with _conn() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS resume_analyses (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                filename    TEXT,
                ats_score   INTEGER,
                result_json TEXT,
                created_at  TEXT
            );

            CREATE TABLE IF NOT EXISTS skill_gaps (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                role        TEXT,
                result_json TEXT,
                created_at  TEXT
            );

            CREATE TABLE IF NOT EXISTS roadmaps (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                role        TEXT,
                result_json TEXT,
                created_at  TEXT
            );

            CREATE TABLE IF NOT EXISTS interview_sessions (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                role        TEXT,
                questions   TEXT,
                created_at  TEXT
            );
        """)


# ── Resume ───────────────────────────────────────────────────────

def save_resume_analysis(filename: str, ats_score: int, result: dict):
    with _conn() as conn:
        conn.execute(
            "INSERT INTO resume_analyses (filename, ats_score, result_json, created_at) VALUES (?,?,?,?)",
            (filename, ats_score, json.dumps(result), datetime.now().isoformat())
        )


def get_recent_analyses(limit: int = 5):
    with _conn() as conn:
        rows = conn.execute(
            "SELECT filename, ats_score, result_json, created_at FROM resume_analyses ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
    return [{"filename": r[0], "ats_score": r[1], "result": json.loads(r[2]), "created_at": r[3]} for r in rows]


# ── Skill Gap ─────────────────────────────────────────────────────

def save_skill_gap(role: str, result: dict):
    with _conn() as conn:
        conn.execute(
            "INSERT INTO skill_gaps (role, result_json, created_at) VALUES (?,?,?)",
            (role, json.dumps(result), datetime.now().isoformat())
        )


# ── Roadmap ───────────────────────────────────────────────────────

def save_roadmap(role: str, result: dict):
    with _conn() as conn:
        conn.execute(
            "INSERT INTO roadmaps (role, result_json, created_at) VALUES (?,?,?)",
            (role, json.dumps(result), datetime.now().isoformat())
        )


# ── Interview ─────────────────────────────────────────────────────

def save_interview_session(role: str, questions: list):
    with _conn() as conn:
        conn.execute(
            "INSERT INTO interview_sessions (role, questions, created_at) VALUES (?,?,?)",
            (role, json.dumps(questions), datetime.now().isoformat())
        )


init_db()
