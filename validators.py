"""Валидаторы входных данных: re.fullmatch, именованные группы, обратные ссылки."""

from __future__ import annotations

import re
from datetime import date
from typing import Optional

ENROLLMENT_RE = re.compile(
    r"^(?P<prefix>EDU)-(?P<year>\d{4})(?P<month>\d{2})-(?P<seq>\d{4})$"
)
COURSE_RE = re.compile(r"^[A-Z]{2}-\d{3}$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
STATUSES = {"new", "on_review", "enrolled", "completed", "cancelled", "paused"}
FORMATS = {"online", "offline"}

# Обратная ссылка: дата вида 2026-09-14, месяц/день с ведущими нулями.
DATE_RE = re.compile(r"^(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})$")

# Пример с обратной ссылкой: парные кавычки одного вида — '...' или "..."
QUOTED_RE = re.compile(r"^(?P<q>['\"])(?P<text>.*?)(?P=q)$")
def validate_enrollment_id(value: str) -> Optional[str]:
    """Проверяет формат EDU-YYYYMM-NNNN. Возвращает причину отказа или None."""
    m = ENROLLMENT_RE.fullmatch(value or "")
    if not m:
        return "enrollment_id: ожидается EDU-YYYYMM-NNNN"
    if not (1 <= int(m.group("month")) <= 12):
        return "enrollment_id: месяц вне диапазона 01..12"
    return None
def validate_email(value: str) -> Optional[str]:
    """Проверяет e-mail через fullmatch. Причина отказа или None."""
    if not value:
        return "email: пустое значение"
    if not EMAIL_RE.fullmatch(value):
        return f"email: некорректный адрес {value!r}"
    return None
def validate_course(value: str) -> Optional[str]:
    """Код курса: две заглавные буквы, дефис, три цифры."""
    if not COURSE_RE.fullmatch(value or ""):
        return f"course_code: некорректный код {value!r}"
    return None
def validate_status(value: str) -> Optional[str]:
    """Статус из фиксированного справочника."""
    if value not in STATUSES:
        return f"status: неизвестный статус {value!r}"
    return None
def validate_format(value: str) -> Optional[str]:
    """Формат обучения: online/offline."""
    if value not in FORMATS:
        return f"format: неизвестный формат {value!r}"
    return None
def validate_date(value: str) -> Optional[str]:
    """Дата YYYY-MM-DD; использует именованные группы и проверку календаря."""
    m = DATE_RE.fullmatch(value or "")
    if not m:
        return f"created_date: ожидается YYYY-MM-DD, получено {value!r}"
    try:
        date(int(m.group("year")), int(m.group("month")), int(m.group("day")))
    except ValueError:
        return "created_date: несуществующая календарная дата"
    return None
def validate_duration(value: str) -> Optional[str]:
    """Длительность — целое положительное число часов."""
    try:
        hours = int(value)
    except (TypeError, ValueError):
        return f"duration_hours: не целое число {value!r}"
    if hours <= 0:
        return "duration_hours: должно быть > 0"
    return None
def validate_enrollment_row(row: dict) -> list[str]:
    """Возвращает список причин отказа для строки заявки (пусто = валидна)."""
    reasons: list[str] = []
    for fn, field in (
        (validate_enrollment_id, "enrollment_id"),
        (validate_email, "student_email"),
        (validate_course, "course_code"),
        (validate_status, "status"),
        (validate_date, "created_date"),
        (validate_duration, "duration_hours"),
        (validate_format, "format"),
    ):
        msg = fn(row.get(field, ""))
        if msg:
            reasons.append(msg)
    return reasons
    
