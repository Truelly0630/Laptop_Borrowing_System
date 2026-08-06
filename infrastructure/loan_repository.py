from abc import ABC, abstractmethod

from domain.loan import Loan


class LoanRepository(ABC):

    @abstractmethod
    def get_active_loan_by_laptop(self, laptop_id: int) -> Loan | None:
        """Returns the active loan for this laptop, or None if it isn't currently borrowed."""
        ...

    @abstractmethod
    def get_active_loan_by_student(self, student_id: int) -> Loan | None:
        """Returns the student's active loan, or None if they have none."""
        ...

    @abstractmethod
    def get_all(self) -> list[Loan]:
        """Returns all loan records."""
        ...

    @abstractmethod
    def add(self, loan: Loan) -> None:
        """Persists a new loan record."""
        ...

    @abstractmethod
    def update(self, loan: Loan) -> None:
        """Updates an existing loan record (e.g. marking it as returned)."""
        ...
