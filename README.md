# Laptop Borrowing System

A laptop borrowing and returns management application built in Python, using **Clean Architecture** and the **Repository design pattern**. Students can borrow and return laptops from a shared pool, with business rules enforced at the service layer and data persisted in SQLite.

## Features

- View which laptops are currently available
- Borrow a laptop (with validation)
- Return a laptop
- Add a new laptop to the pool
- Clear, descriptive error messages for invalid operations

## Business Rules

- A laptop cannot be borrowed if it is already on loan.
- A student may only hold one active loan at a time.
- Every loan lasts exactly seven days from the borrow date.
- Returning a laptop makes it available again immediately.

## Architecture

This project follows Clean Architecture, with dependencies always pointing inward:

```
domain/            → core business objects (Laptop, Student, Loan) — no external dependencies
application/       → business rules and orchestration (LoanService)
infrastructure/    → abstract repository interfaces + concrete SQLite implementations
presentation/      → entry points (command-line interface, and a Flask web interface)
```

Key design decisions:
- **Availability, due dates, and overdue status are always derived, never stored.** A laptop has no `is_available` field — whether it's free is computed by checking for an active loan. This avoids any possibility of stale/inconsistent data.
- **Business logic depends only on abstractions.** `LoanService` never talks to SQLite directly — it depends on abstract `LaptopRepository`, `StudentRepository`, and `LoanRepository` interfaces (Dependency Inversion Principle), so the persistence layer could be swapped out without touching business logic.
- **Every domain object validates itself at construction**, raising `ValueError` with a clear message on invalid data (negative IDs, empty required fields, invalid date ordering, etc.).

## Project Structure

```
laptop_borrowing/
├── domain/
│   ├── laptop.py
│   ├── student.py
│   └── loan.py
├── application/
│   └── loan_service.py
├── infrastructure/
│   ├── laptop_repository.py          (abstract interface)
│   ├── student_repository.py         (abstract interface)
│   ├── loan_repository.py            (abstract interface)
│   ├── sqlite_laptop_repository.py   (concrete implementation)
│   ├── sqlite_student_repository.py  (concrete implementation)
│   ├── sqlite_loan_repository.py     (concrete implementation)
│   └── database.py                   (schema setup)
└── presentation/
    ├── main.py                       (command-line interface)
    ├── app.py                        (Flask web interface — in progress)
    └── templates/                    (HTML templates for the web interface)
```

## Tech Stack

- Python 3.12
- SQLite (via the standard library `sqlite3` module)
- Flask (web interface)
- No other external dependencies for the core application

## Getting Started

### Prerequisites
- Python 3.10+
- Flask (`pip install flask`), only needed for the web interface

### Running the command-line interface

From the project root:

```bash
python presentation/main.py
```

If you get a `ModuleNotFoundError`, run it with the project root on the Python path instead:

```bash
PYTHONPATH=. python presentation/main.py
```

You'll see a menu:

```
1. View available laptops
2. Borrow a laptop
3. Return a laptop
4. Add a new laptop
5. Exit
```

**Note:** there is currently no menu option to register a new student — students are assumed to already exist in the database (added directly, e.g. via a setup script), since the brief did not require student self-registration.

### Running the web interface

*(In progress.)* Once complete, this will be run with:

```bash
PYTHONPATH=. python presentation/app.py
```

and accessed in a browser at `http://localhost:5000`.

## Status

- ✅ Domain layer, repository interfaces, SQLite implementations, and service layer — complete and manually tested
- ✅ Command-line interface — complete and working
- 🚧 Flask web interface — in progress
- ⬜ Automated test suite — not yet added

## Author

Built by Luster Truelly Dibakwane as a learning project focused on software architecture, SOLID principles, and design patterns rather than feature count.
