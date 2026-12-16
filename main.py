import sqlite3

connection = sqlite3.connect("employees.db")
cursor = connection.cursor()


cursor.execute( """ CREATE TABLE IF NOT EXISTS employees(emp_id TEXT PRIMARY_KEY, name TEXT, department TEXT, salary REAL)""")

connection.commit()


employees = {}

def add_employee():
    try:
        emp_id = int(input("Enter the employee Id"))
        if emp_id <= 0:
            print("Employee ID must be positive")
            return
        

    except ValueError:
        print("Ivalid employee ID")
        return
    
    name = input("enter Employee name: ")
    if not name.strip():
        print("Name cannot be empty ")
        return
    
    dept = input("enter the department: ")
    if not dept.strip():
        print("Department cannot be empty ")
        return
    
    try:
        salary = float(input("Enter the salary: "))
        if salary <= 0:
            print("Salary cannot be less than zero")
            return
        
    except ValueError:
        print("Invalid Salary")
        return

    try:
        cursor.execute("""INSERT INTO employees(emp_id, name, department, salary) VALUES(?,?,?,?)""",(emp_id,name,dept,salary))
        connection.commit()
        print("Employee added successfully !")

    except sqlite3.IntegrityError:
        print("EmpID already exists")

    # employees[emp_id]={
    #     "name":name,
    #     "department" : dept,
    #     "salary": salary
    # }


def view_employee():
    try:
        cursor.execute("""SELECT * FROM employees""")
        record = cursor.fetchall()
        if not record:
            print("No Employee records available.")
            return
    
        for emp_id, name, dept, salary in record:
            print("Employee id: ",emp_id)
            print("Employee name: ",name)
            print("Department: ", dept)
            print("Salary: ",salary)
    except sqlite3.Error as e:
        print("Database Error: ",e)

def search_employee():
    try:
        emp_id = int(input("Enter the employee id to search: "))
        if emp_id <= 0:
            print("Employee ID cannot be negative")
            return
    except ValueError:
        print("Employee ID cannot be non numeric value")
        return
    
    cursor.execute("SELECT * FROM employees where emp_id = ?",(emp_id,))
    record = cursor.fetchone()
    if record:
        print("Employee id: ",record[0])
        print("Employee name: ",record[1])
        print("Employee Department: ",record[2])
        print("Employee Salary: ",record[3])
    else:
        print("Employee not found.")


def delete_employee():
    emp_id = input("Enter the emp id that u want to delete: ")
    cursor.execute("SELECT * FROM employees where emp_id = ?",(emp_id,))
    record = cursor.fetchone()

    if not record:
        print("No employee found ")
    else:
        opt = input(f"Do you really wanna delete emoloyee {emp_id} ? (Y/N)")
        if opt == "y" or opt == "Y":
            cursor.execute("DELETE FROM employees WHERE emp_id =?",(emp_id,))
            connection.commit()
            print("Employee record deleted successfully.")
        elif opt == "n" or opt =="N":
            print("Okay no deletion of any records.")
        else:
            print("invalid choice")

def update_employee():
    try:
        emp_id = int(input("Enter the employee id to update: "))
        if emp_id <= 0:
            print("Employee ID has to be greater than 0")
            return
    except ValueError:
        print("Enter an integer value")
        return
    cursor.execute("SELECT * FROM employees WHERE emp_id = ?",(emp_id,))

    record = cursor.fetchone()

    if not record:
        print("Employee not found ")
        return
    else:
        print("1. Update the name")
        print("2. Update the Department")
        print("3. Update the salary")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter the updated name: ").strip()
            if not name:
                print("Name cannot be empty")
                return
            cursor.execute("UPDATE employees SET name = ? WHERE emp_id = ?",(name,emp_id))
        elif choice =="2":
            dept = input("Enter the updated department").strip()
            if not dept:
                print("Department cannot be empty")
                return
            cursor.execute("UPDATE employees SET department = ? WHERE emp_id = ?",(dept,emp_id))
        elif choice == "3":
            try:
                sal = float(input("Enter the updated salary: "))
                if sal <= 0:
                    print("Salary needs to be greater than 0")
                    return
            except ValueError:
                print("Salary needs to be integer value")
                return
            cursor.execute("UPDATE employees SET salary = ? WHERE emp_id = ?",(sal,emp_id))
        else:
            print("Invalid choice")
            return
    connection.commit()
    print("Employee details updated successfully !")

def calculate_salary():
     total = 0
     for emp_id, details in employees.items():
        total += details["salary"]
        
     print(total)

    

# =================================MAIN MENU====================================

while True:
    print("\n Employee Management System")
    print("1. Add Employees")
    print("2. View Employees")
    print("3. Search Employees")
    print("4. Update Employees")
    print("5. Delete Employees")
    # print("6. Calculate Total Salary")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employee()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_employee()

    elif choice == "5":
        delete_employee()
        
    # elif choice == "6":
    #     calculate_salary()


    elif choice == "6":
        print("Exiting")
        break
    else:
        print("Invalid option, Try again !")

