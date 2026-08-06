from datetime import date, timedelta


class Loan:
    def __init__(
        self,
        id: int,
        student_id: int,
        laptop_id: int,
        start_date: date,
        returned_date: date | None = None,
    ) -> None:
        if student_id < 0:
            raise ValueError("Student ID cannot be negative, please provide the correct student ID")
        if laptop_id < 0:
            raise ValueError("Laptop ID cannot be negative, please provide the correct laptop ID")
        if returned_date is not None and returned_date < start_date:
            raise ValueError("Returned date cannot be before start date")

        self.id = id
        self.student_id = student_id
        self.laptop_id = laptop_id
        self.start_date = start_date
        self.returned_date = returned_date

    def due_date(self) -> date:
        return self.start_date + timedelta(days=7)

    def is_overdue(self, reference_date: date | None = None) -> bool:
        if self.returned_date is not None:
            return False
        if reference_date is None:
            reference_date = date.today()
        return self.due_date() < reference_date
