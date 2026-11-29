import unittest

from src.reports import generate_class_summary, generate_report
from tests.helpers import make_students


class TestReports(unittest.TestCase):
    def setUp(self):
        self.students = make_students()

    def test_report_card_pass(self):
        text = generate_report(self.students["101"])
        for expected in ("REPORT CARD", "Asha Patel", "Average     : 90.00",
                         "Grade       : A+", "Result      : PASS", "90.00% (OK)"):
            self.assertIn(expected, text)

    def test_report_card_fail_and_shortage(self):
        text = generate_report(self.students["102"])
        self.assertIn("Result      : FAIL", text)
        self.assertIn("History", text)
        self.assertIn("SHORTAGE", text)

    def test_class_summary_ranking(self):
        text = generate_class_summary(self.students)
        self.assertIn("Students      : 2", text)
        self.assertLess(text.index("Asha Patel"), text.rindex("Ravi Kumar"))
        self.assertIn("Passed / Failed: 1 / 1", text)
        self.assertIn("Ravi Kumar (102)", text)

    def test_class_summary_empty(self):
        self.assertEqual(generate_class_summary({}), "No student records available.")


if __name__ == "__main__":
    unittest.main()
