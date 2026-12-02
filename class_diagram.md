+---------------------------+
| Enrollment |
+---------------------------+
| + enrollment_id: str |
| + student_email: str |
| + course_code: str |
| - _status: str |
| + duration_hours: int |
| - _history: list[tuple] |
+---------------------------+
| + status: str {property} |
| + history() -> list[copy] |
| + to_dict() -> dict |
+---------------------------+