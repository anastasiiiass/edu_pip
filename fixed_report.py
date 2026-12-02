"""Исправленный модуль отчётности. Исходный buggy_report.py не изменялся."""

from __future__ import annotations

import sqlite3


def load_enrollments(db_path: str) -> list[tuple]:
    """Список кортежей (enrollment_id, status, duration_hours)."""
    with sqlite3.connect(db_path) as conn:
        return conn.execute(
            "SELECT enrollment_id, status, duration_hours FROM enrollments"
        ).fetchall()


def average_duration(rows: list[tuple]) -> float:
    """Средняя трудоёмкость; защита от пустого списка и None."""
    if not rows:
        return 0.0
    total = 0
    n = 0
    for _, _, hours in rows:
        if hours is None:
            continue
        total += hours
        n += 1
    return total / n if n else 0.0


def top_courses(rows: list[tuple], limit: int = 3) -> list[tuple]:
    """Топ курсов по числу заявок (исправлена сортировка — по убыванию)."""
    counts: dict[str, int] = {}
    for row in rows:
        counts[row[0]] = counts.get(row[0], 0) + 1
    ordered = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    return ordered[:limit]


def find_by_status(rows: list[tuple], status: str) -> list[tuple]:
    """Заявки с заданным статусом. НЕ мутирует входной список."""
    return [r for r in rows if r[1] == status]


def report_line(enrollment_id: str, status: str) -> str:
    """Строка отчёта; использует f-string, а не конкатенацию с не-str."""
    return f"Заявка {enrollment_id} в статусе {status}"