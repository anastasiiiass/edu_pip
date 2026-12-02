"""Пакетная загрузка с доказательством атомарности commit/rollback."""

from __future__ import annotations

import sqlite3
from typing import Iterable

DB = "edu.db"

INSERT_ENROLLMENT = (
    "INSERT INTO enrollments "
    "(enrollment_id, student_email, course_code, status, created_date, "
    " duration_hours, format) VALUES (?, ?, ?, ?, ?, ?, ?)"
)


def load_batch(conn: sqlite3.Connection, rows: Iterable[tuple]) -> int:
    """Загружает пакет в одной транзакции; при ошибке — rollback."""
    cur = conn.cursor()
    try:
        conn.execute("BEGIN")
        cur.executemany(INSERT_ENROLLMENT, list(rows))
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        raise
    return cur.rowcount


def _count(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0]


def prove_rollback() -> None:
    """Доказывает, что после rollback частичных изменений нет."""
    with sqlite3.connect(DB) as conn:
        before = _count(conn)
        bad_batch = [
            ("EDU-209901-0001", "ivanov@example.com", "PY-100", "new",
             "2026-01-01", 10, "online"),
            ("EDU-209901-0002", "no-such@example.com", "PY-100", "new",
             "2026-01-01", 10, "online"),  # нарушение FK
        ]
        try:
            load_batch(conn, bad_batch)
        except sqlite3.Error as exc:
            print("Ожидаемая ошибка:", exc)
        after = _count(conn)
        print(f"before={before} after={after} -> rollback корректен: {before == after}")
        assert before == after


def prove_in_memory() -> None:
    """Тест атомарности на :memory: (без файла)."""
    conn = sqlite3.connect(":memory:")
    
    # Создаём схему таблицы прямо здесь (не читаем другие файлы)
    conn.executescript("""
        CREATE TABLE enrollments (
            enrollment_id TEXT PRIMARY KEY,
            student_email TEXT NOT NULL,
            course_code   TEXT NOT NULL,
            status        TEXT NOT NULL,
            created_date  TEXT NOT NULL,
            duration_hours INTEGER NOT NULL,
            format        TEXT NOT NULL
        );
    """)
    conn.commit()
    
    try:
        # Пытаемся вставить дубликат первичного ключа (A-1)
        load_batch(conn, [
            ("A-1", "x@example.com", "PY-100", "new", "2026-01-01", 10, "online"),
            ("A-1", "x@example.com", "PY-100", "new", "2026-01-01", 10, "online"),
        ])
    except sqlite3.IntegrityError as exc:
        print(":memory: rollback:", exc)
        
    # Проверяем, что после отката в базе 0 строк
    n = conn.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0]
    assert n == 0, "после rollback в :memory: должны быть 0 строк"
    print(":memory: тест атомарности пройден")

if __name__ == "__main__":
    prove_rollback()
    prove_in_memory()