class Зачисление:
    def __init__(self, enrollment_id: str, student_email: str, course_code: str, duration_hours: int):
        self.enrollment_id = enrollment_id
        self.student_email = student_email
        self.course_code = course_code
        self.duration_hours = duration_hours
        self._status = "pending"  # начальный статус
        self._история = []        # список кортежей

    @property
    def статус(self) -> str:
        return self._status

    def история(self) -> list:
        # Возвращает копию истории, чтобы защитить внутренние данные
        return self._история.copy()

    def to_dict(self) -> dict:
        return {
            "enrollment_id": self.enrollment_id,
            "student_email": self.student_email,
            "course_code": self.course_code,
            "duration_hours": self.duration_hours,
            "status": self._status,
            "history": self._история
        }
