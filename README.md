# Laptop Borrowing System

A laptop borrowing and returns system built in Python with **Clean Architecture** and the **Repository pattern**. Students can borrow and return laptops from a shared pool. Business rules are enforced in a service layer, and data is stored in SQLite. The system has two interfaces, a command-line menu and a Flask web interface, and both use the same business logic.

## Screenshot

Home page of the Laptop Borrowing System(doccuments/homepage.png)

## Features

- View which laptops are currently available
- Borrow a laptop
- Return a laptop (the return message reports how many days overdue it was, if late)
- Add a new laptop to the pool
- Clear error messages for every invalid operation

## Business rules

- A laptop cannot be borrowed if it is already on loan.
- A student can only hold one active loan at a time.
- A loan lasts seven days from the borrow date.
- Returning a laptop makes it available again immediately.

## Architecture

Dependencies only point inward:

```
domain/           core business objects (Laptop, Student, Loan), no outside dependencies
application/      business rules and orchestration (LoanService)
infrastructure/   abstract repository interfaces and their SQLite implementations
presentation/     entry points: command-line interface (main.py) and Flask web app (app.py)
```

Key design decisions:

- **Availability is derived, never stored.** A laptop has no `is_available` field. It is available when no active loan exists for it. Due dates and overdue status are also computed from the loan's start date.
- **Business logic depends on abstractions.** `LoanService` only knows the `LaptopRepository`, `StudentRepository` and `LoanRepository` interfaces, never SQLite. The concrete classes are created in one place, the entry point, and passed in.
- **Domain objects validate themselves.** Invalid data (negative ids, empty fields, a return date before the start date) raises a `ValueError` with a clear message when the object is created.
- **The presentation layer only translates.** Both interfaces call the same `LoanService` methods and show any `ValueError` to the user instead of crashing.

## Project structure

```
Laptop_Borrowing_System/
├── domain/
│   ├── laptop.py
│   ├── student.py
│   └── loan.py
├── application/
│   └── loan_service.py
├── infrastructure/
│   ├── laptop_repository.py           abstract interface
│   ├── student_repository.py          abstract interface
│   ├── loan_repository.py             abstract interface
│   ├── sqlite_laptop_repository.py
│   ├── sqlite_student_repository.py
│   ├── sqlite_loan_repository.py
│   └── database.py                    connection and schema setup
└── presentation/
    ├── main.py                        command-line interface
    ├── app.py                         Flask web interface
    ├── templates/                     index, borrow, return, add_laptop (Jinja2)
    └── static/                        style.css and the home page video
```

## Tech stack

- Python 3.10 or newer
- SQLite (standard library `sqlite3`)
- Flask, with Jinja2 templates, HTML, CSS and a little JavaScript for the web interface

## Getting started

### Install

```bash
pip install flask
```

Flask is only needed for the web interface. The command-line interface uses the standard library alone.

### Run the web interface

From the project root, in **Git Bash**:

```bash
PYTHONPATH=. python presentation/app.py
```

In **PowerShell**:

```powershell
$env:PYTHONPATH = "."
python presentation/app.py
```

Then open `http://127.0.0.1:5000` in your browser. Press `Ctrl + C` in the terminal to stop the server.

Pages:

| URL | Purpose |
|---|---|
| `/` | Home page |
| `/add-laptop` | Add a laptop to the pool |
| `/borrow` | Borrow an available laptop |
| `/return` | Return a laptop |

### Run the command-line interface

```bash
PYTHONPATH=. python presentation/main.py
```

Always run both from the project root, so they use the same `laptop_borrowing.db` file. The database and its tables are created automatically on first run.

## Adding a student

Students are not registered through either interface, because the brief did not require it. A student must exist in the database before they can borrow. To add one, run a short one-off script from the project root:

```python
from infrastructure.database import setup_database
from infrastructure.sqlite_student_repository import SqliteStudentRepository
from domain.student import Student

conn = setup_database("laptop_borrowing.db")
repo = SqliteStudentRepository(conn)

repo.add(Student(
    id=1,
    name="Example Student",
    course="Computer Science",
    year_of_study=2,
    email="student@example.com",
))
```

Save it as `add_student.py` in the project root and run `PYTHONPATH=. python add_student.py`. Each student needs a unique id and a unique email.

## Notes

- The home page background video is not stored in the repository. To use your own, put an `.mp4` in `presentation/static/` and update the filename in `presentation/templates/index.html`.
- The database connection is created with `check_same_thread=False`, because Flask handles requests on separate threads. This suits a local, single-user project. A production system would open a connection per request.

## Status

- Domain, repository interfaces, SQLite implementations and service layer: complete
- Command-line interface: complete
- Flask web interface (add, borrow and return pages): complete
- Automated tests: not yet added, so testing so far has been manual

## Author

Luster Truelly Dibakwane. Built as a learning project focused on architecture, SOLID principles and design patterns.