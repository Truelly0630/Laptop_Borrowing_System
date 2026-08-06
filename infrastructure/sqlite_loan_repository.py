import sqlite3
from datetime import date

from domain.loan import Loan
from infrastructure.loan_repository import LoanRepository


class SqliteLoanRepository(LoanRepository):
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def get_active_loan_by_laptop(self, laptop_id: int) -> Loan | None:
        cursor = self._conn.execute(
            "SELECT * FROM loans WHERE laptop_id = ? AND returned_date IS NULL",
            (laptop_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return self._row_to_loan(row)

    def get_active_loan_by_student(self, student_id: int) -> Loan | None:
        cursor = self._conn.execute(
            "SELECT * FROM loans WHERE student_id = ? AND returned_date IS NULL",
            (student_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return self._row_to_loan(row)

    def get_all(self) -> list[Loan]:
        cursor = self._conn.execute("SELECT * FROM loans")
        rows = cursor.fetchall()
        return [self._row_to_loan(row) for row in rows]

    def add(self, loan: Loan) -> None:
        self._conn.execute(
            "INSERT INTO loans (id, student_id, laptop_id, start_date, returned_date) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                loan.id,
                loan.student_id,
                loan.laptop_id,
                loan.start_date.isoformat(),
                loan.returned_date.isoformat() if loan.returned_date else None,
            ),
        )
        self._conn.commit()

    def update(self, loan: Loan) -> None:
        self._conn.execute(
            "UPDATE loans SET student_id = ?, laptop_id = ?, "
            "start_date = ?, returned_date = ? WHERE id = ?",
            (
                loan.student_id,
                loan.laptop_id,
                loan.start_date.isoformat(),
                loan.returned_date.isoformat() if loan.returned_date else None,
                loan.id,
            ),
        )
        self._conn.commit()

    def _row_to_loan(self, row: tuple) -> Loan:
        return Loan(
            id=row[0],
            student_id=row[1],
            laptop_id=row[2],
            start_date=date.fromisoformat(row[3]),
            returned_date=date.fromisoformat(row[4]) if row[4] else None,
        )
