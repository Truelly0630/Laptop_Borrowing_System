from application.loan_service import LoanService
from domain.laptop import Laptop
from infrastructure.database import setup_database
from infrastructure.sqlite_laptop_repository import SqliteLaptopRepository
from infrastructure.sqlite_loan_repository import SqliteLoanRepository
from infrastructure.sqlite_student_repository import SqliteStudentRepository

# 1. Create the shared database connection and ensure schema exists
conn = setup_database("laptop_borrowing.db")

# 2. Build the three concrete repositories, all sharing the same connection
laptop_repo = SqliteLaptopRepository(conn)
student_repo = SqliteStudentRepository(conn)
loan_repo = SqliteLoanRepository(conn)

# 3. Build the service, injecting all three repositories
loan_service = LoanService(laptop_repo, loan_repo, student_repo)

# Menu loop
while True:
    print("\n1. View available laptops")
    print("2. Borrow a laptop")
    print("3. Return a laptop")
    print("4. Add a new laptop")
    print("5. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        laptops = loan_service.get_available_laptops()
        if not laptops:
            print("No laptops are currently available.")
        else:
            print("\nAvailable laptops:")
            for laptop in laptops:
                print(f"  ID {laptop.id}: {laptop.brand} {laptop.model} ({laptop.storage_gb} GB)")

    elif choice == "2":
        try:
            student_id = int(input("Enter your student ID: "))
            laptop_id = int(input("Enter the laptop ID to borrow: "))
        except ValueError:
            print("Error: Student ID and Laptop ID must be whole numbers.")
            continue
        try:
            loan = loan_service.borrow_laptop(student_id, laptop_id)
            print(f"Laptop {loan.laptop_id} borrowed successfully. Due back on {loan.due_date()}.")
        except ValueError as e:
            print(f"Error: {e}")

    elif choice == "3":
        try:
            laptop_id = int(input("Enter the laptop ID to return: "))
        except ValueError:
            print("Error: Laptop ID must be a whole number.")
            continue
        try:
            loan = loan_service.return_laptop(laptop_id)
            message = f"Laptop {loan.laptop_id} returned."
            if loan.returned_date > loan.due_date():
                days_late = (loan.returned_date - loan.due_date()).days
                message += f" (Overdue by {days_late} day(s).)"
            print(message)
        except ValueError as e:
            print(f"Error: {e}")

    elif choice == "4":
        try:
            brand = input("Enter brand: ").strip()
            model = input("Enter model: ").strip()
            serial = input("Enter serial number: ").strip()
            storage_str = input("Enter storage (GB): ").strip()
            storage_gb = int(storage_str)
        except ValueError:
            print("Error: Storage must be a whole number.")
            continue
        all_laptops = laptop_repo.get_all()
        new_id = max((l.id for l in all_laptops), default=0) + 1
        try:
            new_laptop = Laptop(
                id=new_id,
                brand=brand,
                model=model,
                serial_number=serial,
                storage_gb=storage_gb,
            )
        except ValueError as e:
            print(f"Error: {e}")
            continue
        laptop_repo.add(new_laptop)
        print(f"Laptop '{new_laptop.brand} {new_laptop.model}' added with ID {new_laptop.id}.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
