
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="employee_db"
)

cursor = con.cursor()

while True:
    print("\n1. Insert Employee")
    print("2. Display Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Salary: "))

        query = "INSERT INTO employee VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (id, name, age, salary))
        con.commit()

        print("Employee Inserted Successfully")

    elif choice == 2:
        cursor.execute("SELECT * FROM employee")
        records = cursor.fetchall()

        for row in records:
            print(row)

    elif choice == 3:
        id = int(input("Enter Employee ID: "))
        salary = float(input("Enter New Salary: "))

        query = "UPDATE employee SET salary = %s WHERE id = %s"
        cursor.execute(query, (salary, id))
        con.commit()

        print("Employee Updated Successfully")

    elif choice == 4:
        id = int(input("Enter Employee ID: "))

        query = "DELETE FROM employee WHERE id = %s"
        cursor.execute(query, (id,))
        con.commit()

        print("Employee Deleted Successfully")

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

cursor.close()
con.close()
