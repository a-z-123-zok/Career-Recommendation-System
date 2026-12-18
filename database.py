"""SQLite storage. The database file is created automatically if missing."""
import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "career_records.db")


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the students table if it does not exist."""
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                age INTEGER NOT NULL,
                qualification TEXT NOT NULL,
                favorite_subject TEXT NOT NULL,
                strongest_subject TEXT NOT NULL,
                skills TEXT NOT NULL,
                interests TEXT NOT NULL,
                working_style TEXT NOT NULL,
                recommended_careers TEXT NOT NULL,
                assessment_date TEXT NOT NULL
            )""")
    return True


def insert_student(profile, recommended_text):
    """Save one assessment and return its new student_id."""
    init_db()
    with _connect() as conn:
        cur = conn.execute(
            """INSERT INTO students (student_name, age, qualification, favorite_subject,
               strongest_subject, skills, interests, working_style, recommended_careers,
               assessment_date) VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (profile["name"], profile["age"], profile["qualification"], profile["favorite_subject"],
             profile["strongest_subject"], ", ".join(profile["skills"]), ", ".join(profile["interests"]),
             profile["working_style"], recommended_text, datetime.now().strftime("%Y-%m-%d %H:%M")))
        return cur.lastrowid


def get_all_students():
    init_db()
    with _connect() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM students ORDER BY student_id DESC")]


def search_students(query):
    """Search by name, qualification, skills, interests or recommended careers."""
    init_db()
    like = f"%{query.strip()}%"
    with _connect() as conn:
        rows = conn.execute(
            """SELECT * FROM students WHERE student_name LIKE ? OR qualification LIKE ?
               OR skills LIKE ? OR interests LIKE ? OR recommended_careers LIKE ?
               OR favorite_subject LIKE ? ORDER BY student_id DESC""", (like,) * 6)
        return [dict(r) for r in rows]


def delete_student(student_id):
    init_db()
    with _connect() as conn:
        conn.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
