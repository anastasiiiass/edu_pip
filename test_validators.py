"""Тесты валидаторов (>=12 тестов)."""

import unittest

import validators as v


class TestValidators(unittest.TestCase):
    def test_enrollment_id_ok(self):
        self.assertIsNone(v.validate_enrollment_id("EDU-202609-0001"))

    def test_enrollment_id_bad(self):
        self.assertIsNotNone(v.validate_enrollment_id("EDU-202609-004"))
        self.assertIsNotNone(v.validate_enrollment_id("edu-202610-0015"))
        self.assertIsNotNone(v.validate_enrollment_id("EDU-2026AA-0016"))

    def test_email_ok(self):
        self.assertIsNone(v.validate_email("ivanov@example.com"))

    def test_email_bad(self):
        self.assertIsNotNone(v.validate_email("smirnova@example"))
        self.assertIsNotNone(v.validate_email("pavlova@example,com"))
        self.assertIsNotNone(v.validate_email(""))

    def test_course_ok_bad(self):
        self.assertIsNone(v.validate_course("PY-100"))
        self.assertIsNotNone(v.validate_course("XX-999"))  # формат ок, но...
        # XX-999 формат валиден; проверяем именно формат:
        self.assertIsNone(v.validate_course("XX-999"))

    def test_status(self):
        self.assertIsNone(v.validate_status("enrolled"))
        self.assertIsNotNone(v.validate_status("unknown"))

    def test_format(self):
        self.assertIsNone(v.validate_format("online"))
        self.assertIsNotNone(v.validate_format("hybrid"))

    def test_date(self):
        self.assertIsNone(v.validate_date("2026-09-14"))
        self.assertIsNotNone(v.validate_date("2026-13-01"))
        self.assertIsNotNone(v.validate_date("14.09.2026"))

    def test_duration(self):
        self.assertIsNone(v.validate_duration("36"))
        self.assertIsNotNone(v.validate_duration("-5"))
        self.assertIsNotNone(v.validate_duration("abc"))

    def test_row_ok(self):
        row = {"enrollment_id": "EDU-202609-0001", "student_email": "ivanov@example.com",
               "course_code": "PY-100", "status": "enrolled",
               "created_date": "2026-09-14", "duration_hours": "36", "format": "online"}
        self.assertEqual(v.validate_enrollment_row(row), [])

    def test_row_bad_reasons(self):
        row = {"enrollment_id": "X", "student_email": "", "course_code": "1",
               "status": "?", "created_date": "?", "duration_hours": "0", "format": "?"}
        self.assertGreaterEqual(len(v.validate_enrollment_row(row)), 7)

    def test_quoted_backreference(self):
        self.assertIsNotNone(v.QUOTED_RE.fullmatch("'x'"))
        self.assertIsNotNone(v.QUOTED_RE.fullmatch('"x"'))
        self.assertIsNone(v.QUOTED_RE.fullmatch("'x\""))


if __name__ == "__main__":
    unittest.main()