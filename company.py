from urllib3.util.ssl_match_hostname import match_hostname

from employee import Employee

class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, new_employee):
        self.employees.append(new_employee)

    def display_employees(self):
        print("Current Employees:")
        for n in self.employees:
            print(n.fname, n.lname)
        print("---------------------")

    def pay_employees(self):
        print("Paying Employees:")
        for n in self.employees:
            print(f"Paycheck for: {n.fname} {n.lname}")
            print(f"Amount: ${n.calculate_paycheck():,.2f}")
            print("----------------------------------")

def main():
    my_company = Company()

    employee1 = Employee("Matt","Bell",60000)
    my_company.add_employee(employee1)
    employee2 = Employee("Ethan","Bell",25000)
    my_company.add_employee(employee2)
    employee3 = Employee("Sophia","Bell",20000)
    my_company.add_employee(employee3)

    my_company.display_employees()
    my_company.pay_employees()

main()
