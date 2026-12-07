class Employee:
    def calculate_salary(self):
        pass


class PermanentEmployee(Employee):
    def __init__(self, Basic_salary, emp_bonus):
        self.Basic_salary = Basic_salary
        self.emp_bonus = emp_bonus

    def calculate_salary(self):
        if self.Basic_salary < 0 or self.emp_bonus < 0:
            print("Invalid salary details")
        else:
            emp_total_salary = self.Basic_salary + self.emp_bonus
            print(f"PERMANENT EMPLOYEE'S TOTAL SALARY: {emp_total_salary}")


class ContractEmployee(Employee):
    def __init__(self, Working_hours, Hourly_rate):
        self.Working_hours = Working_hours
        self.Hourly_rate = Hourly_rate

    def calculate_salary(self):
        if self.Working_hours < 0 or self.Hourly_rate < 0:
            print("Invalid salary details")
        else:
            emp_total_salary = self.Working_hours * self.Hourly_rate
            print(f"CONTRACT EMPLOYEE'S SALARY: {emp_total_salary}")


class Intern(Employee):
    def __init__(self, Daily_stipend, no_of_working_days):
        self.Daily_stipend = Daily_stipend
        self.no_of_working_days = no_of_working_days

    def calculate_salary(self):
        if self.Daily_stipend < 0 or self.no_of_working_days < 0:
            print("Invalid salary details")
        else:
            emp_total = self.Daily_stipend * self.no_of_working_days
            print(f"INTERN'S TOTAL SALARY: {emp_total}")


obj1 = PermanentEmployee(75000, 2500)
obj2 = ContractEmployee(7, 59)
obj3 = Intern(2500, 90)

obj1.calculate_salary()
obj2.calculate_salary()
obj3.calculate_salary()
