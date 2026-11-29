# Student Record and Academic Management System (Version 3)

A modular, console-based Python application that stores student records
permanently in files and handles user errors gracefully.

**Features:** add / search / update / delete students · marks, average and grade
calculation · attendance tracking · report cards · class summary with ranking ·
permanent storage (JSON + CSV) · full input validation and exception handling ·
automated tests (44).

## Requirements
- Python 3.9 or newer
- No external packages

## Run
```bash
git clone https://github.com/<your-username>/student-record-management-system.git
cd student-record-management-system
python main.py
```

## Run the tests
```bash
python -m unittest discover -s tests -t . -v
```

## Menu
| Option | Action |
|---|---|
| 1 | Add student (roll no, name, 5 subject marks, attendance) |
| 2 | Search by roll number or part of a name |
| 3 | Update name, one subject's marks, or attendance |
| 4 | Delete a student (asks for confirmation) |
| 5 | View all students |
| 6 | Generate and save a report card → `reports/report_<roll>.txt` |
| 7 | Class summary with ranking → `reports/class_summary.txt` |
| 8 | Save data |
| 9 | Load data from disk |
| 0 | Exit |

Changes are saved automatically after every add / update / delete.

## Grading rules (editable in `src/config.py`)
| Average | Grade | | Average | Grade |
|---|---|---|---|---|
| 90–100 | A+ | | 50–59.99 | C |
| 80–89.99 | A | | 40–49.99 | D |
| 70–79.99 | B+ | | below 40 | F |
| 60–69.99 | B | | | |

A student **passes** only if every subject is ≥ 40. Attendance below **75%** is flagged as a shortage.

## Project structure
```
student-record-management-system/
├── main.py                 # entry point
├── src/
│   ├── config.py           # paths, subjects, grade scale
│   ├── exceptions.py       # custom exceptions
│   ├── validators.py       # input validation
│   ├── calculations.py     # total, average, grade, attendance
│   ├── student_ops.py      # add / search / update / delete
│   ├── file_handler.py     # load_data, save_data, CSV, log, report files
│   ├── reports.py          # report card + class summary text
│   └── app.py              # menu and user interaction
├── data/                   # students.json (+ marks.csv, attendance.csv, activity_log.txt)
├── reports/                # generated report cards and summaries
├── tests/                  # unit, file, exception, boundary, integration tests
├── docs/                   # design documents (see below)
└── screenshots/
```

## Documentation
| Document | File |
|---|---|
| Functional Design Document | [docs/functional_design.md](docs/functional_design.md) |
| Algorithm Design Report | [docs/algorithms.md](docs/algorithms.md) |
| Flowchart Collection | [docs/flowcharts.md](docs/flowcharts.md) |
| Pseudocode Document | [docs/pseudocode.md](docs/pseudocode.md) |
| Function Library documentation | [docs/function_documentation.md](docs/function_documentation.md) |
| File Handling / File Structure | [docs/file_structure.md](docs/file_structure.md) |
| Exception Handling Report | [docs/exception_handling_report.md](docs/exception_handling_report.md) |
| Test Cases | [docs/test_cases.md](docs/test_cases.md) |
| Testing Report | [docs/testing_report.md](docs/testing_report.md) |

## Author
<Your Name> – <Course / Roll No.>
