"""End-to-end tests: drive the real menu with scripted keyboard input."""

import builtins
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from src.app import run
from src.file_handler import load_data

ADD_ASHA = ["1", "101", "Asha Patel", "90", "85", "70", "60", "95", "45", "50"]


def run_app(inputs, data_file, reports_dir):
    """Run the app with scripted input; return everything it printed."""
    feed = iter(inputs)

    def fake_input(prompt=""):
        try:
            return next(feed)
        except StopIteration:
            raise EOFError from None  # what input() does when stdin is closed

    out = io.StringIO()
    with mock.patch.object(builtins, "input", fake_input):
        with contextlib.redirect_stdout(out):
            run(data_file, reports_dir)
    return out.getvalue()


class TestIntegration(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        root = Path(self._tmp.name)
        self.data_file = root / "data" / "students.json"
        self.reports = root / "reports"

    def tearDown(self):
        self._tmp.cleanup()

    def test_full_workflow_with_invalid_inputs(self):
        inputs = [
            "x",                                   # invalid menu choice
            "5",                                   # view all on empty db
            "1", "bad roll!", "101", "Asha Patel",  # invalid roll, then valid
            "abc", "90", "85", "70", "101", "60", "95",  # invalid + out-of-range marks
            "60", "50",                            # attended > total ...
            "45", "50",                            # ... then valid
            "1", "101",                            # duplicate roll number
            "2", "asha",                           # search
            "2", "zzz",                            # search miss
            "3", "101", "2", "history", "x", "88",  # update marks (invalid then valid)
            "6", "101",                            # report card
            "7",                                   # class summary
            "6", "999",                            # missing student
            "4", "101", "n",                       # delete cancelled
            "4", "101", "y",                       # delete confirmed
            "0",
        ]
        output = run_app(inputs, self.data_file, self.reports)
        for expected in ("Invalid menu choice", "No student records available",
                         "Invalid roll number", "Marks must be a number",
                         "Marks must be between", "cannot exceed total",
                         "already exists", "No student matches",
                         "No student found with roll number 999",
                         "REPORT CARD", "CLASS SUMMARY", "Deletion cancelled",
                         "Record deleted", "Goodbye"):
            self.assertIn(expected, output)
        self.assertTrue((self.reports / "report_101.txt").exists())
        self.assertTrue((self.reports / "class_summary.txt").exists())
        self.assertEqual(load_data(self.data_file), {})

    def test_data_persists_between_runs(self):
        run_app([*ADD_ASHA, "0"], self.data_file, self.reports)
        self.assertEqual(list(load_data(self.data_file)), ["101"])
        output = run_app(["5", "0"], self.data_file, self.reports)
        self.assertIn("Loaded 1 student record(s)", output)
        self.assertIn("Asha Patel", output)

    def test_delete_is_autosaved_and_load_matches_disk(self):
        run_app([*ADD_ASHA, "0"], self.data_file, self.reports)
        output = run_app(["4", "101", "y", "9", "5", "0"], self.data_file, self.reports)
        self.assertIn("0 record(s) loaded", output)
        self.assertIn("No student records available", output)

    def test_corrupt_file_does_not_crash(self):
        self.data_file.parent.mkdir(parents=True)
        self.data_file.write_text("garbage", encoding="utf-8")
        output = run_app(["0"], self.data_file, self.reports)
        self.assertIn("not valid JSON", output)
        self.assertIn("Goodbye", output)

    def test_closed_input_exits_cleanly(self):
        output = run_app([], self.data_file, self.reports)  # input() raises EOFError
        self.assertIn("Input closed", output)
        self.assertIn("Goodbye", output)


if __name__ == "__main__":
    unittest.main()
