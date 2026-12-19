# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"ID: {self.emp_id} | Name: {self.name} | "
                f"Department: {self.department}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


def main():
    employees = []
    print("--- EMPLOYEE PAYROLL ENTRY ---")
    count = int(input("How many employees? "))

    for _ in range(count):
        print("\n1. Full-time  2. Part-time  3. Intern")
        kind = input("Employee type: ").strip()
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")

        if kind == "1":
            salary = float(input("Base salary: "))
            hra = float(input("HRA: "))
            da = float(input("DA: "))
            bonus = float(input("Bonus: "))
            employee = FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus)
        elif kind == "2":
            rate = float(input("Hourly rate: "))
            hours = float(input("Hours worked this month: "))
            employee = PartTimeEmployee(emp_id, name, department, rate, hours)
        elif kind == "3":
            stipend = float(input("Fixed stipend: "))
            attendance = float(input("Attendance factor (0 to 1): "))
            if not 0 <= attendance <= 1:
                print("Attendance factor must be between 0 and 1.")
                continue
            employee = Intern(emp_id, name, department, stipend, attendance)
        else:
            print("Invalid employee type; record skipped.")
            continue
        employees.append(employee)

    print("\n--- MONTHLY PAYROLL REPORT ---")
    total_expenditure = 0
    for employee in employees:
        salary = employee.calculate_salary()
        total_expenditure += salary
        print(employee.display_info())
        print(f"Monthly salary: Rs. {salary:,.2f}\n")
    print(f"Total monthly expenditure: Rs. {total_expenditure:,.2f}")


if __name__ == "__main__":
    main()
