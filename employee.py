class Employee:
    def __init__(self, fname, lname, salary):
        self.fname = str(fname)
        self.lname = str(lname)
        self.salary = float(salary)

    def calculate_paycheck(self):
        return self.salary / 52
