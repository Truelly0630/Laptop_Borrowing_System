import sqlite3

from domain.student import Student
from infrastructure.student_repository import StudentRepository


class SqliteStudentRepository(StudentRepository):
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def get_by_id(self, student_id: int) -> Student | None:
        cursor = self._conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return Student(
            id=row[0],
            name=row[1],
            course=row[2],
            year_of_study=row[3],
            email=row[4],
        )

    def add(self, student: Student) -> None:
        self._conn.execute(
            "INSERT INTO students (id, name, course, year_of_study, email) VALUES (?, ?, ?, ?, ?)",
            (student.id, student.name, student.course, student.year_of_study, student.email),
        )
        self._conn.commit()
