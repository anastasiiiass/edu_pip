"""Очередь проверки заявок: две эквивалентные реализации.

Модуль читает enrollments_raw.csv и формирует очередь заявок,
требующих ручной проверки (статус new/on_review, некорректный e-mail и т.п.).
Исходный список строк не мутируется.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict, deque
from typing import Iterable

RAW_PATH = "enrollments_raw.csv"
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
REVIEW_STATUSES = {"new", "on_review"}


def load_rows(path: str = RAW_PATH) -> list[dict]:
    """Читает сырые заявки и возвращает список словарей (копии строк)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]
def needs_review(row: dict) -> bool:
    """Признак необходимости ручной проверки заявки."""
    email_ok = bool(EMAIL_RE.fullmatch(row.get("student_email") or ""))
    return (row.get("status") in REVIEW_STATUSES) or (not email_ok)

# Реализация A: comprehension + filter/map/lambda
def build_queue_comprehension(rows: Iterable[dict]) -> list[dict]:
    """Очередь через list comprehension; возвращает новые dict-копии."""
    return [dict(r) for r in rows if needs_review(r)]
def build_queue_filter_map(rows: Iterable[dict]) -> list[dict]:
    """Эквивалент через filter/map/lambda."""
    selected = filter(lambda r: needs_review(r), rows)
    return list(map(lambda r: dict(r), selected))

# Реализация B: deque + Counter + defaultdict 
def build_queue_deque(rows: Iterable[dict]) -> deque[dict]:
    """Очередь на collections.deque; исходные строки не мутируются."""
    q: deque[dict] = deque()
    for r in rows:
        if needs_review(r):
            q.append(dict(r))
    return q
def queue_statistics(queue: Iterable[dict]) -> dict:
    """Агрегаты по очереди: Counter по статусам, defaultdict по причинам."""
    by_status: Counter[str] = Counter()
    by_reason: defaultdict[str, int] = defaultdict(int)
    for r in queue:
        by_status[r.get("status", "?")] += 1
        if not EMAIL_RE.fullmatch(r.get("student_email") or ""):
            by_reason["bad_email"] += 1
        if r.get("status") in REVIEW_STATUSES:
            by_reason["status_requires_review"] += 1
    return {"by_status": dict(by_status), "by_reason": dict(by_reason)}
def _signature(items: Iterable[dict]) -> list[tuple]:
    """Устойчивая сигнатура набора для доказательства эквивалентности."""
    return sorted(
        (r.get("enrollment_id"), r.get("status"), r.get("student_email"))
        for r in items
    )
def main() -> None:
    rows = load_rows()
    snapshot = [dict(r) for r in rows]  

    a1 = build_queue_comprehension(rows)
    a2 = build_queue_filter_map(rows)
    b = list(build_queue_deque(rows))

    assert _signature(a1) == _signature(a2) == _signature(b), "pipeline не эквивалентны"
    assert rows == snapshot, "исходные данные были мутированы!"

    print("Всего строк:", len(rows))
    print("В очереди проверки:", len(a1))
    print("Эквивалентность A1 == A2 == B:", _signature(a1) == _signature(b))
    print("Исходные данные не изменены:", rows == snapshot)
    print("Статистика:", queue_statistics(a1))

if __name__ == "__main__":
    main()