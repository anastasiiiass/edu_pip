"""ETL: CSV -> SQLite. Extract / Validate / Load, трассировка отказов, идемпотентность."""

from __future__ import annotations

import csv
import sqlite3
from collections import Counter
from pathlib import Path

from validators import validate_enrollment_row

RAW = "enrollments_raw.csv"
DB = "edu.db"
REJECTED = "rejected_enrollments.csv"
REPORT = "etl_report.txt"


def extract(path: str = RAW) -> list[dict]:
    """Читает сырые заявки в память (копии строк)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]


def validate(rows: list[dict]) -> tuple[list[dict], list[tuple[dict, str]]]:
    """Разделяет строки на валидные и отклонённые с причинами."""
    ok: list[dict] = []
    rejected: list[tuple[dict, str]] = []
    seen: set[str] = set()
    for r in rows:
        reasons = validate_enrollment_row(r)
        eid = r.get("enrollment_id", "")
        if eid in seen:
            reasons.append("duplicate: повторный enrollment_id")
        if reasons:
            rejected.append((r, "; ".join(reasons)))
        else:
            seen.add(eid)
            ok.append(r)
    return ok, rejected


INSERT = (
    "INSERT OR IGNORE INTO enrollments "
    "(enrollment_id, student_email, course_code, status, created_date, "
    " duration_hours, format) VALUES (?, ?, ?, ?, ?, ?, ?)"
)


def load(rows: list[dict], db_path: str = DB) -> int:
    """Идемпотентная загрузка: INSERT OR IGNORE, одна транзакция."""
    with sqlite3.connect(db_path) as conn:
        conn.execute("BEGIN")
        cur = conn.executemany(
            INSERT,
            [
                (r["enrollment_id"], r["student_email"], r["course_code"],
                 r["status"], r["created_date"], int(r["duration_hours"]),
                 r["format"])
                for r in rows
            ],
        )
        conn.commit()
        return cur.rowcount


def write_rejected(rejected: list[tuple[dict, str]], path: str = REJECTED) -> None:
    """Пишет отклонённые строки с причинами (трассируемость)."""
    fields = ["enrollment_id", "student_email", "course_code", "status",
              "created_date", "duration_hours", "format", "reason"]
    
    with open(path, "w", encoding="utf-8", newline="") as f:
        # extrasaction='ignore' спасает от ключа None (лишние запятые в CSV)
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        for row, reason in rejected:
            # Явно формируем словарь только из известных полей
            out = {k: row.get(k, "") for k in fields if k != "reason"}
            out["reason"] = reason
            w.writerow(out)

def main() -> None:
    rows = extract()
    ok, rejected = validate(rows)
    inserted = load(ok)
    write_rejected(rejected)

    reasons = Counter()
    for _, reason in rejected:
        reasons[reason.split(";")[0]] += 1

    report = [
        f"Всего строк: {len(rows)}",
        f"Валидных: {len(ok)}",
        f"Отклонено: {len(rejected)}",
        f"Вставлено (INSERT OR IGNORE): {inserted}",
        "Причины отказов:",
        *[f"  - {k}: {v}" for k, v in reasons.items()],
        "Идемпотентность: повторный запуск не создаёт дублей (INSERT OR IGNORE).",
    ]
    text = "\n".join(report)
    Path(REPORT).write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()