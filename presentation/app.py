from flask import Flask, render_template, request
from infrastructure.database import setup_database
from infrastructure.sqlite_laptop_repository import SqliteLaptopRepository
from infrastructure.sqlite_student_repository import SqliteStudentRepository
from infrastructure.sqlite_loan_repository import SqliteLoanRepository
from application.loan_service import LoanService
from domain.laptop import Laptop
import sqlite3

app = Flask(__name__)

conn = setup_database("laptop_borrowing.db")
laptop_repo = SqliteLaptopRepository(conn)
student_repo = SqliteStudentRepository(conn)
loan_repo = SqliteLoanRepository(conn)
loan_service = LoanService(laptop_repo, loan_repo, student_repo)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/borrow", methods=["GET", "POST"])
def borrow_laptop():
    if request.method == "POST":
        try:
            student_id = int(request.form["student_id"])
            laptop_id = int(request.form["laptop_id"])                       # read and convert the laptop id, like student_id above
            loan = loan_service.borrow_laptop(student_id, laptop_id)     # which service method, and with which arguments?
            message = {"success": f"Laptop {loan.laptop_id} borrowed. Due back on {loan.due_date()}."}
        except ValueError as e:
            message = {"error": str(e)}
    else:
        message = {}

    available = loan_service.get_available_laptops()   # fetched AFTER the borrow, so the list is fresh
    return render_template("borrow.html", laptops=available, **message)

@app.route("/return", methods=["GET", "POST"])
def return_laptop():
    if request.method == "POST":
        try:
            laptop_id = int(request.form["laptop_id"])
            loan = loan_service.return_laptop(laptop_id)

            message = f"Laptop {loan.laptop_id} returned."
            if loan.returned_date > loan.due_date():
                days_late = (loan.returned_date - loan.due_date()).days
                message += f" It was {days_late} day(s) overdue."

            return render_template("return.html", success=message)
        except ValueError as e:
            return render_template("return.html", error=str(e))

    return render_template("return.html")

@app.route('/add-laptop', methods=['GET', 'POST'])
def add_laptop():
    if request.method == "POST":
        # 1. Read the four form values
        brand = request.form.get('brand')
        model = request.form.get('model')
        serial_number = request.form.get('serial_number')
        storage_gb = request.form.get('storage_gb')

        try:
            # 2. Build the new id using get_all()
            all_laptops = laptop_repo.get_all()
            # max(..., default=0) + 1 handles the empty-list case in one line
            new_id = max((laptop.id for laptop in all_laptops), default=0) + 1

            # 3. Create the Laptop object
            new_laptop = Laptop(
                id=new_id,
                brand=brand,
                model=model,
                serial_number=serial_number,
                storage_gb=int(storage_gb)
            )

            # 4. Call laptop_repo.add(new_laptop)
            laptop_repo.add(new_laptop)

            # Success message — replaces the commented-out redirect
            return render_template("add_laptop.html", success="Laptop added successfully.")

        except ValueError as e:
            return render_template("add_laptop.html", error=str(e))

        except sqlite3.IntegrityError:
            return render_template(
                "add_laptop.html",
                error="A laptop with that serial number already exists."
            )

    # GET request — just render the empty form
    return render_template("add_laptop.html")

if __name__ == "__main__":
    app.run(debug=True)