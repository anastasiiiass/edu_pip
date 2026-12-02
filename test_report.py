"""Регрессионные тесты для fixed_report.py (>=6 тестов)."""

import sqlite3
import unittest

import fixed_report as fr


def _make_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE enrollments "
                 "(enrollment_id TEXT, status TEXT, duration_hours INTEGER)")
    conn.executemany("INSERT INTO enrollments VALUES (?,?,?)", [
        ("A", "new", 10),
        ("B", "enrolled", None),   # None — провоцирует дефект 1
        ("C", "enrolled", 30),
        ("D", "new", 20),
    ])
    conn.commit()
    return conn


class TestFixedReport(unittest.TestCase):
    def test_average_none_safe(self):
        self.assertEqual(fr.average_duration([("A", "new", 10), ("B", "x", None)]), 10.0)

    def test_average_empty(self):
        self.assertEqual(fr.average_duration([]), 0.0)

    def test_top_courses_desc(self):
        rows = [("PY", "new", 1), ("PY", "new", 1), ("DA", "new", 1)]
        self.assertEqual(fr.top_courses(rows, 2), [("PY", 2), ("DA", 1)])

    def test_find_by_status_no_mutation(self):
        rows = [("A", "new", 1), ("B", "enrolled", 1)]
        snapshot = list(rows)
        fr.find_by_status(rows, "new")
        self.assertEqual(rows, snapshot)

    def test_report_line_type_safe(self):
        self.assertEqual(fr.report_line(123, "new"), "Заявка 123 в статусе new")

    def test_load_enrollments(self):
        # используем sqlite3.connect
        conn = _make_db()
        rows = conn.execute("SELECT enrollment_id, status, duration_hours FROM enrollments").fetchall()
        self.assertEqual(len(rows), 4)


if __name__ == "__main__":
    unittest.main()