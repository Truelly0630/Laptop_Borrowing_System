class Student:
    def __init__(
        self,
        id: int,
        name: str,
        course: str,
        year_of_study: int,
        email: str,
    ) -> None:
        if id < 0:
            raise ValueError("id cannot be negative")
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        if not course or not course.strip():
            raise ValueError("course cannot be empty")
        if year_of_study < 1 or year_of_study > 7:
            raise ValueError("year_of_study must be between 1 and 7")
        if not email or "@" not in email:
            raise ValueError("email must contain '@' and not be empty")

        self.id = id
        self.name = name
        self.course = course
        self.year_of_study = year_of_study
        self.email = email
