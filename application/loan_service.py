from datetime import date

from domain.laptop import Laptop
from domain.loan import Loan
from infrastructure.laptop_repository import LaptopRepository
from infrastructure.loan_repository import LoanRepository
from infrastructure.student_repository import StudentRepository


class LoanService:
    def __init__(
        self,
        laptop_repo: LaptopRepository,
        loan_repo: LoanRepository,
        student_repo: StudentRepository,
    ):
        self._laptop_repo = laptop_repo
        self._loan_repo = loan_repo
        self._student_repo = student_repo

    def get_available_laptops(self) -> list[Laptop]:
        available = []
        all_laptops = self._laptop_repo.get_all()
        for laptop in all_laptops:
            active_loan = self._loan_repo.get_active_loan_by_laptop(laptop.id)
            if active_loan is None:
                available.append(laptop)
        return available

    def borrow_laptop(self, student_id: int, laptop_id: int) -> Loan:
        laptop = self._laptop_repo.get_by_id(laptop_id)
        if laptop is None:
            raise ValueError(f"Laptop with id {laptop_id} does not exist")

        student = self._student_repo.get_by_id(student_id)
        if student is None:
            raise ValueError(f"Student with id {student_id} does not exist")

        active_loan = self._loan_repo.get_active_loan_by_laptop(laptop_id)
        if active_loan is not None:
            raise ValueError(f"Laptop {laptop_id} is already on loan")

        student_loan = self._loan_repo.get_active_loan_by_student(student_id)
        if student_loan is not None:
            raise ValueError(f"Student {student_id} already has an active loan")

        all_loans = self._loan_repo.get_all()
        new_id = max((loan.id for loan in all_loans), default=0) + 1

        start_date = date.today()

        new_loan = Loan(
            id=new_id,
            student_id=student_id,
            laptop_id=laptop_id,
            start_date=start_date,
            returned_date=None,
        )

        self._loan_repo.add(new_loan)

        return new_loan

    def return_laptop(self, laptop_id: int) -> Loan:
        active_loan = self._loan_repo.get_active_loan_by_laptop(laptop_id)
        if active_loan is None:
            raise ValueError(f"No active loan found for laptop {laptop_id}")

        active_loan.returned_date = date.today()
        self._loan_repo.update(active_loan)

        return active_loan
