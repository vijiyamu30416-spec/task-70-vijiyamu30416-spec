from person import Person

class Employee(Person):
    def __init__(self, emp_id, name, salary):
        super().__init__(emp_id, name)
        self.salary = salary

    def calculate_salary(self):
        return self.salary