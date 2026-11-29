import unittest

from src.exceptions import (
    InvalidAttendanceError, InvalidMarksError, InvalidMenuChoiceError,
    InvalidNameError, InvalidRollNumberError, InvalidSubjectError,
)
from src.validators import (
    validate_attendance, validate_marks, validate_menu_choice,
    validate_name, validate_roll_number, validate_subject,
)


class TestMarks(unittest.TestCase):
    def test_boundaries_accepted(self):
        self.assertEqual(validate_marks("0"), 0.0)
        self.assertEqual(validate_marks("100"), 100.0)
        self.assertEqual(validate_marks(" 72.5 "), 72.5)

    def test_boundaries_rejected(self):
        for bad in ("-0.01", "100.01", "101", "-5"):
            with self.subTest(bad=bad), self.assertRaises(InvalidMarksError):
                validate_marks(bad)

    def test_non_numeric_rejected(self):
        for bad in ("abc", "", "  ", "nan", "inf", "12a"):
            with self.subTest(bad=bad), self.assertRaises(InvalidMarksError):
                validate_marks(bad)


class TestRollNumber(unittest.TestCase):
    def test_valid_normalised(self):
        self.assertEqual(validate_roll_number(" cs23 "), "CS23")
        self.assertEqual(validate_roll_number("1"), "1")
        self.assertEqual(validate_roll_number("A" * 10), "A" * 10)

    def test_invalid(self):
        for bad in ("", "  ", "A" * 11, "10-1", "ab cd", "#12"):
            with self.subTest(bad=bad), self.assertRaises(InvalidRollNumberError):
                validate_roll_number(bad)


class TestNameSubjectAttendanceMenu(unittest.TestCase):
    def test_name(self):
        self.assertEqual(validate_name("  Asha   Patel "), "Asha Patel")
        for bad in ("", "A", "R2D2", "12345"):
            with self.subTest(bad=bad), self.assertRaises(InvalidNameError):
                validate_name(bad)

    def test_subject_case_insensitive(self):
        self.assertEqual(validate_subject("computer science"), "Computer Science")
        with self.assertRaises(InvalidSubjectError):
            validate_subject("Art")

    def test_attendance(self):
        self.assertEqual(validate_attendance("0", "10"), (0, 10))
        self.assertEqual(validate_attendance(10, 10), (10, 10))
        for a, t in (("11", "10"), ("-1", "10"), ("5", "0"), ("x", "10"), ("2.5", "10")):
            with self.subTest(a=a, t=t), self.assertRaises(InvalidAttendanceError):
                validate_attendance(a, t)

    def test_menu_choice(self):
        self.assertEqual(validate_menu_choice(" 3 ", ("1", "3")), "3")
        for bad in ("", "9", "one"):
            with self.subTest(bad=bad), self.assertRaises(InvalidMenuChoiceError):
                validate_menu_choice(bad, ("1", "3"))


if __name__ == "__main__":
    unittest.main()
