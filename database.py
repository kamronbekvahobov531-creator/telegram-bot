from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Optional

DB_PATH = Path(__file__).resolve().parent / "bot.db"


@contextmanager
def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.row_factory = sqlite3.Row
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    with get_conn() as conn:
        # Users table
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                username TEXT,
                join_date TEXT NOT NULL,
                quiz_score INTEGER DEFAULT 0
            );
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_users_join_date ON users(join_date);"
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_users_quiz_score ON users(quiz_score DESC);"
        )

        # News table
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                link TEXT,
                source TEXT,
                created_at TEXT NOT NULL
            );
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_news_created_at ON news(created_at DESC);"
        )

        # Courses table
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_courses_category ON courses(category);"
        )

        # Quiz questions table
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS quiz_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                option_a TEXT NOT NULL,
                option_b TEXT NOT NULL,
                option_c TEXT NOT NULL,
                option_d TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                category TEXT NOT NULL
            );
            """
        )

        # Quiz results table
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                question_id INTEGER NOT NULL,
                is_correct INTEGER NOT NULL,
                answered_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (question_id) REFERENCES quiz_questions(id)
            );
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_quiz_results_user ON quiz_results(user_id);"
        )


def upsert_user_start(telegram_id: int, full_name: str, username: str | None) -> bool:
    """Returns True if user inserted for the first time, else False."""
    joined = datetime.utcnow().isoformat(timespec="seconds")
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT id FROM users WHERE telegram_id = ? LIMIT 1;", (telegram_id,)
        )
        if cur.fetchone() is not None:
            return False

        conn.execute(
            """
            INSERT INTO users (telegram_id, full_name, username, join_date, quiz_score)
            VALUES (?, ?, ?, ?, 0);
            """,
            (telegram_id, full_name, username, joined),
        )
        return True


def get_total_users() -> int:
    with get_conn() as conn:
        cur = conn.execute("SELECT COUNT(*) AS c FROM users;")
        return int(cur.fetchone()["c"])


def _count_added_on(predicate_sql: str, params: tuple) -> int:
    with get_conn() as conn:
        cur = conn.execute(
            f"SELECT COUNT(*) AS c FROM users WHERE {predicate_sql};", params
        )
        return int(cur.fetchone()["c"])


def get_stats() -> tuple[int, int, int]:
    """Returns (today, this_month, this_year) based on UTC join_date."""
    now = datetime.utcnow()
    today = date.today().isoformat()
    month = now.strftime("%Y-%m")
    year = now.strftime("%Y")

    today_count = _count_added_on("join_date LIKE ? || '%'", (today,))
    month_count = _count_added_on("join_date LIKE ? || '%'", (month,))
    year_count = _count_added_on("join_date LIKE ? || '%'", (year,))
    return today_count, month_count, year_count


def get_monthly_subscribers() -> int:
    """Returns count of users who joined in the current month."""
    now = datetime.utcnow()
    month = now.strftime("%Y-%m")
    return _count_added_on("join_date LIKE ? || '%'", (month,))


def get_today_users() -> int:
    """Returns count of users who joined today."""
    now = datetime.utcnow()
    today = date.today().isoformat()
    return _count_added_on("join_date LIKE ? || '%'", (today,))


def get_quiz_participants() -> int:
    """Returns count of unique users who have taken the quiz."""
    with get_conn() as conn:
        cur = conn.execute("SELECT COUNT(DISTINCT user_id) AS c FROM quiz_results;")
        return int(cur.fetchone()["c"])


# News functions
def add_news(title: str, content: str, link: str = None, source: str = None) -> bool:
    """Add a news item. Returns True if successful."""
    try:
        created_at = datetime.utcnow().isoformat(timespec="seconds")
        with get_conn() as conn:
            conn.execute(
                """
                INSERT INTO news (title, content, link, source, created_at)
                VALUES (?, ?, ?, ?, ?);
                """,
                (title, content, link, source, created_at),
            )
        return True
    except Exception:
        return False


def get_news(limit: int = 10) -> list[dict]:
    """Get recent news items."""
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT * FROM news ORDER BY created_at DESC LIMIT ?;",
            (limit,),
        )
        return [dict(row) for row in cur.fetchall()]


# Courses functions
def add_course(title: str, description: str, category: str) -> bool:
    """Add a course. Returns True if successful."""
    try:
        created_at = datetime.utcnow().isoformat(timespec="seconds")
        with get_conn() as conn:
            conn.execute(
                """
                INSERT INTO courses (title, description, category, created_at)
                VALUES (?, ?, ?, ?);
                """,
                (title, description, category, created_at),
            )
        return True
    except Exception:
        return False


def get_courses(category: Optional[str] = None) -> list[dict]:
    """Get courses, optionally filtered by category."""
    with get_conn() as conn:
        if category:
            cur = conn.execute(
                "SELECT * FROM courses WHERE category = ? ORDER BY created_at DESC;",
                (category,),
            )
        else:
            cur = conn.execute(
                "SELECT * FROM courses ORDER BY created_at DESC;"
            )
        return [dict(row) for row in cur.fetchall()]


# Quiz functions
def add_quiz_question(question: str, option_a: str, option_b: str, 
                     option_c: str, option_d: str, correct_answer: str, 
                     category: str) -> bool:
    """Add a quiz question. Returns True if successful."""
    try:
        with get_conn() as conn:
            conn.execute(
                """
                INSERT INTO quiz_questions (question, option_a, option_b, option_c, option_d, correct_answer, category)
                VALUES (?, ?, ?, ?, ?, ?, ?);
                """,
                (question, option_a, option_b, option_c, option_d, correct_answer, category),
            )
        return True
    except Exception:
        return False


def get_random_question() -> Optional[dict]:
    """Get a random quiz question."""
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT * FROM quiz_questions ORDER BY RANDOM() LIMIT 1;"
        )
        row = cur.fetchone()
        return dict(row) if row else None


def record_quiz_result(user_id: int, question_id: int, is_correct: bool) -> bool:
    """Record a quiz result and update user score. Returns True if successful."""
    try:
        answered_at = datetime.utcnow().isoformat(timespec="seconds")
        with get_conn() as conn:
            # Record the result
            conn.execute(
                """
                INSERT INTO quiz_results (user_id, question_id, is_correct, answered_at)
                VALUES (?, ?, ?, ?);
                """,
                (user_id, question_id, 1 if is_correct else 0, answered_at),
            )
            
            # Update user score if correct
            if is_correct:
                conn.execute(
                    """
                    UPDATE users SET quiz_score = quiz_score + 1 WHERE id = ?;
                    """,
                    (user_id,),
                )
        return True
    except Exception:
        return False


def get_user_by_telegram_id(telegram_id: int) -> Optional[dict]:
    """Get user by Telegram ID."""
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT * FROM users WHERE telegram_id = ? LIMIT 1;",
            (telegram_id,),
        )
        row = cur.fetchone()
        return dict(row) if row else None


def get_top_users(limit: int = 10) -> list[dict]:
    """Get top users by quiz score."""
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT * FROM users ORDER BY quiz_score DESC LIMIT ?;",
            (limit,),
        )
        return [dict(row) for row in cur.fetchall()]


def get_all_users() -> list[dict]:
    """Get all users for broadcast."""
    with get_conn() as conn:
        cur = conn.execute("SELECT telegram_id FROM users;")
        return [dict(row) for row in cur.fetchall()]

