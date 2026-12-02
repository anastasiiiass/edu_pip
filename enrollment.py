"""Класс Enrollment с инкапсуляцией, property и историей изменений."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

ALLOWED_TRANSITIONS: dict[str, set[str]] = {
    "new": {"on_review", "cancelled"},
    "on_review": {"enrolled", "cancelled"},
    "enrolled": {"completed", "paused", "cancelled"},
    "paused": {"enrolled", "cancelled"},
    "completed": set(),
    "cancelled": set(),
}


@dataclass
class Enrollment:
    """Заявка на обучение с историей изменений.

    Инкапсуляция: поля скрыты за property; внешний код не может напрямую
    изменить _history или присвоить запрещённый статус.
    """

    enrollment_id: str
    student_email: str
    course_code: str
    _status: str
    duration_hours: int
    _history: list[tuple[str, str, datetime]] = field(default_factory=list, repr=False)

    def __post_init__(self) -> None:
        if self._status not in ALLOWED_TRANSITIONS:
            raise ValueError(f"Неизвестный статус: {self._status}")
        self._history.append(("created", self._status, datetime.now(timezone.utc)))

    @property
    def status(self) -> str:
        """Текущий статус заявки (только чтение)."""
        return self._status

    @status.setter
    def status(self, new_status: str) -> None:
        """Смена статуса с проверкой допустимого перехода."""
        if new_status not in ALLOWED_TRANSITIONS:
            raise ValueError(f"Неизвестный статус: {new_status}")
        if new_status not in ALLOWED_TRANSITIONS[self._status]:
            raise ValueError(
                f"Недопустимый переход {self._status} -> {new_status}"
            )
        old, self._status = self._status, new_status
        self._history.append(("status", f"{old} -> {new_status}",
                              datetime.now(timezone.utc)))

    def history(self) -> list[tuple[str, str, datetime]]:
        """Возвращает КОПИЮ истории (внешний код не может её мутировать)."""
        return list(self._history)

    def to_dict(self) -> dict[str, Any]:
        """Сериализуемое представление."""
        return {
            "enrollment_id": self.enrollment_id,
            "student_email": self.student_email,
            "course_code": self.course_code,
            "status": self._status,
            "duration_hours": self.duration_hours,
        }