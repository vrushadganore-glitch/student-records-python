import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.exceptions import DataFileError
from src.file_handler import append_activity, load_data, save_data, save_report
from tests.helpers import make_students


class TestFiles(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.file = self.dir / "data" / "students.json"

    def tearDown(self):
        self._tmp.cleanup()

    def test_round_trip_creates_folders(self):
        students = make_students()
        save_data(students, self.file)
        self.assertEqual(load_data(self.file), students)

    def test_missing_file_returns_empty(self):
        self.assertEqual(load_data(self.dir / "nope.json"), {})

    def test_corrupt_json_is_backed_up(self):
        self.file.parent.mkdir()
        self.file.write_text("{ not json", encoding="utf-8")
        with self.assertRaises(DataFileError):
            load_data(self.file)
        self.assertTrue(self.file.with_name("students.json.corrupt").exists())
        self.assertFalse(self.file.exists())

    def test_invalid_content_rejected(self):
        self.file.parent.mkdir()
        bad = {"students": [{"roll_no": "1", "name": "Test User", "marks": {}, "attendance": {}}]}
        self.file.write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(DataFileError):
            load_data(self.file)
        self.file.write_text(json.dumps({"wrong": []}), encoding="utf-8")
        with self.assertRaises(DataFileError):
            load_data(self.file)

    def test_csv_exports(self):
        save_data(make_students(), self.file)
        with (self.file.parent / "marks.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([r["roll_no"] for r in rows], ["101", "102"])
        self.assertEqual(rows[0]["grade"], "A+")
        with (self.file.parent / "attendance.csv").open(newline="", encoding="utf-8") as f:
            att = list(csv.DictReader(f))
        self.assertEqual(att[0]["percentage"], "90.0")
        self.assertEqual(att[1]["status"], "SHORTAGE")

    def test_no_temp_file_left_behind(self):
        save_data(make_students(), self.file)
        self.assertEqual(list(self.file.parent.glob("*.tmp")), [])

    def test_append_activity_appends(self):
        log = self.dir / "log.txt"
        append_activity("first", log)
        append_activity("second", log)
        lines = log.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].endswith("| first"))

    def test_save_report(self):
        path = save_report("report_101.txt", "hello", self.dir / "reports")
        self.assertEqual(path.read_text(encoding="utf-8"), "hello\n")


if __name__ == "__main__":
    unittest.main()
