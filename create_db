"""Создание схемы edu.db (SQLite)."""

from __future__ import annotations

import sqlite3

DB = "edu.db"

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS students (
    student_email TEXT PRIMARY KEY,
    full_name     TEXT NOT NULL,
    phone         TEXT,
    registered_date TEXT
);

CREATE TABLE IF NOT EXISTS courses (
    course_code TEXT PRIMARY KEY,
    title       TEXT NOT NULL,
    price_rub   INTEGER NOT NULL,
    default_format TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id  TEXT PRIMARY KEY,
    student_email  TEXT NOT NULL,
    course_code    TEXT NOT NULL,
    status         TEXT NOT NULL,
    created_date   TEXT NOT NULL,
    duration_hours INTEGER NOT NULL,
    format         TEXT NOT NULL,
    FOREIGN KEY (student_email) REFERENCES students(student_email),
    FOREIGN KEY (course_code)   REFERENCES courses(course_code)
);

CREATE INDEX IF NOT EXISTS idx_enrollments_status ON enrollments(status);
CREATE INDEX IF NOT EXISTS idx_enrollments_course ON enrollments(course_code);
"""


def create_schema(db_path: str = DB) -> None:
    """Создаёт все таблицы и индексы (idempotent)."""
    with sqlite3.connect(db_path) as conn:
        conn.executescript(SCHEMA)
        conn.commit()


if __name__ == "__main__":
    create_schema()
    print("Схема создана в", DB)