from typing import List, Tuple, Dict, Any
```python
class Зачисление:
    def __init__(self, enrollment_id: str, student_email: str, course_code: str, duration_hours: int):
        self.enrollment_id = enrollment_id
        self.student_email = student_email
        self.course_code = course_code
        self.duration_hours = duration_hours
        self._status = "pending"  # начальный статус
        self._история: List[Tuple[str, str]] = []  # список кортежей (например: (дата, действие))

    @property
    def статус(self) -> str:
        """Возвращает текущий статус зачисления."""
        return self._status

    @статус.setter
    def статус(self, новый_статус: str):
        """Позволяет изменить статус и автоматически записывает это в историю."""
        # Записываем в историю изменение статуса
        self._история.append((self._status, новый_статус))
        self._status = новый_статус

    def история(self) -> List[Tuple[str, str]]:
        """Возвращает копию истории, чтобы защитить внутренние данные от случайного изменения."""
        return self._история.copy()

    def to_dict(self) -> Dict[str, Any]:
        """Сериализует объект в словарь для сохранения в JSON или БД."""
        return {
            "enrollment_id": self.enrollment_id,
            "student_email": self.student_email,
            "course_code": self.course_code,
            "duration_hours": self.duration_hours,
            "status": self._status,
            "history": self._история
        }