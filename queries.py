"""Параметризованные запросы к edu.db (DB-API 2.0, без конкатенации)."""

from __future__ import annotations

import sqlite3
from typing import Iterable

DB = "edu.db"


def count_by_status(conn: sqlite3.Connection) -> list[tuple[str, int]]:
    """Количество заявок по статусам."""
    sql = "SELECT status, COUNT(*) FROM enrollments GROUP BY status ORDER BY 2 DESC"
    return conn.execute(sql).fetchall()


def top_courses(conn: sqlite3.Connection, limit: int = 3) -> list[tuple[str, int]]:
    """Топ курсов по числу заявок (параметризованный LIMIT)."""
    sql = ("SELECT course_code, COUNT(*) AS c FROM enrollments "
           "GROUP BY course_code ORDER BY c DESC LIMIT ?")
    return conn.execute(sql, (limit,)).fetchall()


def by_status(conn: sqlite3.Connection, status: str) -> list[tuple]:
    """Заявки с заданным статусом — параметр передаётся отдельно."""
    sql = ("SELECT enrollment_id, student_email, course_code, duration_hours "
           "FROM enrollments WHERE status = ? ORDER BY enrollment_id")
    return conn.execute(sql, (status,)).fetchall()


def avg_duration(conn: sqlite3.Connection) -> float:
    """Средняя длительность (NULL-safe)."""
    sql = "SELECT AVG(duration_hours) FROM enrollments"
    return conn.execute(sql).fetchone()[0] or 0.0


def main() -> None:
    with sqlite3.connect(DB) as conn:
        print("По статусам:", count_by_status(conn))
        print("Топ-3 курсов:", top_courses(conn, 3))
        print("Статус enrolled:", by_status(conn, "enrolled"))
        print("Средняя длительность:", avg_duration(conn))


if __name__ == "__main__":
    main()