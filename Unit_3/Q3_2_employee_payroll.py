# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, f"Monthly salary: {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus
    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked
    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend, self.attendance_factor = stipend, attendance_factor
    def calculate_salary(self):
        return self.stipend * self.attendance_factor

staff = [
    FullTimeEmployee("E01", "Asha", "IT", 30000, hra=6000, da=3000, bonus=2000),
    PartTimeEmployee("E02", "Ravi", "Sales", 0, hourly_rate=300, hours_worked=60),
    Intern("E03", "Neha", "HR", 0, stipend=10000, attendance_factor=.9)
]
total = 0
print("MONTHLY PAYROLL REPORT")
for employee in staff:
    employee.display_info()
    total += employee.calculate_salary()
print("Total expenditure:", f"{total:.2f}")
