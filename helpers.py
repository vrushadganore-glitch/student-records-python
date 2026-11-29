"""Shared test data."""

from src import config


def sample_marks(value=70):
    return {subject: value for subject in config.SUBJECTS}


def make_students():
    from src.student_ops import add_student

    students = {}
    add_student(students, "101", "Asha Patel", sample_marks(90), 45, 50)
    add_student(students, "102", "Ravi Kumar", {**sample_marks(60), "History": 35}, 30, 50)
    return students
