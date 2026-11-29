import unittest

from src.calculations import (
    attendance_status, best_and_worst_subject, calculate_attendance_percentage,
    calculate_average, calculate_grade, calculate_total, has_passed,
)
from src.exceptions import InvalidAttendanceError, InvalidMarksError


class TestCalculations(unittest.TestCase):
    def test_total_and_average(self):
        marks = {"A": 80, "B": 90, "C": 70}
        self.assertEqual(calculate_total(marks), 240)
        self.assertEqual(calculate_average(marks), 80.0)
        self.assertEqual(calculate_average({}), 0.0)

    def test_grade_boundaries(self):
        cases = {
            100: "A+", 90: "A+", 89.99: "A", 80: "A", 79.99: "B+", 70: "B+",
            69.99: "B", 60: "B", 59.99: "C", 50: "C", 49.99: "D", 40: "D",
            39.99: "F", 0: "F",
        }
        for average, expected in cases.items():
            with self.subTest(average=average):
                self.assertEqual(calculate_grade(average), expected)

    def test_grade_out_of_range(self):
        for bad in (-1, 100.5):
            with self.subTest(bad=bad), self.assertRaises(InvalidMarksError):
                calculate_grade(bad)

    def test_attendance(self):
        self.assertEqual(calculate_attendance_percentage(45, 50), 90.0)
        self.assertEqual(calculate_attendance_percentage(0, 50), 0.0)
        self.assertEqual(attendance_status(75), "OK")
        self.assertEqual(attendance_status(74.99), "SHORTAGE")
        with self.assertRaises(InvalidAttendanceError):
            calculate_attendance_percentage(1, 0)

    def test_best_worst_and_pass(self):
        marks = {"A": 55, "B": 99, "C": 40}
        self.assertEqual(best_and_worst_subject(marks), (("B", 99), ("C", 40)))
        self.assertTrue(has_passed(marks))
        self.assertFalse(has_passed({"A": 39.99, "B": 99}))


if __name__ == "__main__":
    unittest.main()
