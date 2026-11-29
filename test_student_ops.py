import unittest

from src.exceptions import (
    DuplicateStudentError, EmptySearchError, InvalidAttendanceError,
    InvalidMarksError, InvalidRollNumberError, InvalidSubjectError,
    StudentNotFoundError, StudentRecordError,
)
from src.student_ops import (
    add_student, delete_student, get_student, search_student, update_student,
)
from tests.helpers import make_students, sample_marks


class TestAdd(unittest.TestCase):
    def test_add_and_normalise(self):
        students = {}
        record = add_student(students, " a1 ", "  Meera   Shah ", sample_marks(80), "40", "50")
        self.assertIn("A1", students)
        self.assertEqual(record["name"], "Meera Shah")
        self.assertEqual(record["attendance"], {"attended": 40, "total": 50})

    def test_duplicate(self):
        students = make_students()
        with self.assertRaises(DuplicateStudentError):
            add_student(students, "101", "Someone", sample_marks(), 1, 2)

    def test_invalid_marks_leaves_dict_unchanged(self):
        students = {}
        with self.assertRaises(InvalidMarksError):
            add_student(students, "7", "Test User", sample_marks(101), 1, 2)
        self.assertEqual(students, {})

    def test_missing_subject_and_unknown_subject(self):
        students = {}
        marks = sample_marks()
        del marks["History"]
        with self.assertRaises(InvalidSubjectError):
            add_student(students, "7", "Test User", marks, 1, 2)
        with self.assertRaises(InvalidSubjectError):
            add_student(students, "7", "Test User", {**sample_marks(), "Art": 50}, 1, 2)

    def test_bad_roll_and_attendance(self):
        with self.assertRaises(InvalidRollNumberError):
            add_student({}, "bad roll!", "Test User", sample_marks(), 1, 2)
        with self.assertRaises(InvalidAttendanceError):
            add_student({}, "8", "Test User", sample_marks(), 5, 2)


class TestSearchGetDelete(unittest.TestCase):
    def setUp(self):
        self.students = make_students()

    def test_search_by_roll_and_name(self):
        self.assertEqual([s["roll_no"] for s in search_student(self.students, "101")], ["101"])
        self.assertEqual([s["roll_no"] for s in search_student(self.students, "KUM")], ["102"])
        self.assertEqual(len(search_student(self.students, "a")), 2)

    def test_search_errors(self):
        with self.assertRaises(StudentNotFoundError):
            search_student(self.students, "zzz")
        with self.assertRaises(EmptySearchError):
            search_student(self.students, "   ")

    def test_get_missing_and_invalid(self):
        with self.assertRaises(StudentNotFoundError):
            get_student(self.students, "999")
        with self.assertRaises(InvalidRollNumberError):
            get_student(self.students, "")

    def test_delete(self):
        removed = delete_student(self.students, "101")
        self.assertEqual(removed["name"], "Asha Patel")
        self.assertNotIn("101", self.students)
        with self.assertRaises(StudentNotFoundError):
            delete_student(self.students, "101")


class TestUpdate(unittest.TestCase):
    def setUp(self):
        self.students = make_students()

    def test_update_each_field(self):
        update_student(self.students, "101", name="Asha P Patel")
        update_student(self.students, "101", marks={"history": 55})
        update_student(self.students, "101", attended=50, total=60)
        record = self.students["101"]
        self.assertEqual(record["name"], "Asha P Patel")
        self.assertEqual(record["marks"]["History"], 55.0)
        self.assertEqual(record["attendance"], {"attended": 50, "total": 60})

    def test_failed_update_changes_nothing(self):
        before = {"name": self.students["101"]["name"],
                  "marks": dict(self.students["101"]["marks"])}
        with self.assertRaises(InvalidMarksError):
            update_student(self.students, "101", name="New Name", marks={"History": 500})
        self.assertEqual(self.students["101"]["name"], before["name"])
        self.assertEqual(self.students["101"]["marks"], before["marks"])

    def test_partial_attendance_validated_against_existing(self):
        with self.assertRaises(InvalidAttendanceError):
            update_student(self.students, "101", attended=60)  # existing total is 50

    def test_nothing_to_update_and_missing(self):
        with self.assertRaises(StudentRecordError):
            update_student(self.students, "101")
        with self.assertRaises(StudentNotFoundError):
            update_student(self.students, "999", name="Ghost Name")


if __name__ == "__main__":
    unittest.main()
