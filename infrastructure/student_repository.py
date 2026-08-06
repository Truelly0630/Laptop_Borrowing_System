from abc import ABC, abstractmethod

from domain.student import Student


class StudentRepository(ABC):

    @abstractmethod
    def get_by_id(self, id: int) -> Student | None:
        """Returns the student with the given id, or None if they don't exist."""
        ...

    @abstractmethod
    def add(self, student: Student) -> None:
        """Persists a new student."""
        ...
