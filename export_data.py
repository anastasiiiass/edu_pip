"""Экспорт агрегатов в JSON и XML с безопасной обработкой внешних ответов."""

from __future__ import annotations

import json
import sqlite3
import xml.etree.ElementTree as ET
from pathlib import Path

DB = "edu.db"
EXTERNAL_HTML = "api_response_error.html"


def build_aggregates(db_path: str = DB) -> dict:
    """Собирает агрегаты из БД."""
    with sqlite3.connect(db_path) as conn:
        by_status = dict(conn.execute(
            "SELECT status, COUNT(*) FROM enrollments GROUP BY status").fetchall())
        top_courses = conn.execute(
            "SELECT course_code, COUNT(*) c FROM enrollments "
            "GROUP BY course_code ORDER BY c DESC LIMIT 3").fetchall()
        avg_dur = conn.execute("SELECT AVG(duration_hours) FROM enrollments").fetchone()[0]
    return {
        "by_status": by_status,
        "top_courses": [{"course": c, "count": n} for c, n in top_courses],
        "avg_duration_hours": round(avg_dur or 0, 2),
    }


def export_json(data: dict, path: str = "report.json") -> None:
    """Пишет JSON с явной кодировкой."""
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def export_xml(data: dict, path: str = "report.xml") -> None:
    """Пишет XML (корректная структура, безопасные теги)."""
    root = ET.Element("report")
    statuses = ET.SubElement(root, "statuses")
    for k, v in data["by_status"].items():
        ET.SubElement(statuses, "status", name=str(k), count=str(v))
    tops = ET.SubElement(root, "top_courses")
    for item in data["top_courses"]:
        ET.SubElement(tops, "course", code=item["course"], count=str(item["count"]))
    ET.SubElement(root, "avg_duration_hours").text = str(data["avg_duration_hours"])
    tree = ET.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)


def safe_parse_external(path: str = EXTERNAL_HTML) -> str:
    """Проверяет внешний ответ ДО json.loads: html -> ошибка, иначе json."""
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    if text.startswith("<"):
        raise ValueError("Внешний ответ не JSON, а HTML — обработка прекращена")
    return json.dumps(json.loads(text))


def main() -> None:
    data = build_aggregates()
    export_json(data)
    export_xml(data)
    print("report.json / report.xml готовы")
    try:
        safe_parse_external()
    except ValueError as exc:
        print("Защита внешнего ответа:", exc)


if __name__ == "__main__":
    main()