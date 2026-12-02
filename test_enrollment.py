"""Тесты класса Enrollment (>=6 тестов)."""

import unittest

from enrollment import Enrollment


class TestEnrollment(unittest.TestCase):
    def setUp(self):
        self.e = Enrollment("EDU-202610-0005", "kozlov@example.com", "WD-300",
                            "on_review", 60)

    def test_initial_status(self):
        self.assertEqual(self.e.status, "on_review")

    def test_valid_transition(self):
        self.e.status = "enrolled"
        self.assertEqual(self.e.status, "enrolled")

    def test_invalid_transition_raises(self):
        with self.assertRaises(ValueError):
            self.e.status = "new"

    def test_history_is_copy(self):
        hist = self.e.history()
        hist.append(("x", "y", None))
        self.assertEqual(len(self.e.history()), 1)

    def test_history_grows(self):
        self.e.status = "enrolled"
        self.assertEqual(len(self.e.history()), 2)

    def test_unknown_status(self):
        with self.assertRaises(ValueError):
            Enrollment("E", "a@b.c", "PY-100", "??", 10)

    def test_to_dict(self):
        self.assertEqual(self.e.to_dict()["status"], "on_review")


if __name__ == "__main__":
    unittest.main()