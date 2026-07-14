from employee import Employee

class Manager(Employee):
    def __init__(self, emp_id, name, salary, bonus):
        super().__init__(emp_id, name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus