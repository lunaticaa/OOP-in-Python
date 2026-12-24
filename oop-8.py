class Employee:
    company = "Google"
    def __init__(self, name, salary):
        self.salary = salary
        self.name = name
    def give_raise(self, raise_salary):

        self.salary += raise_salary
    @classmethod
    def from_monthly_salary(cls, name,current_salary):
        salary_year = current_salary * 12
        return cls(name, salary_year)

    @staticmethod
    def is_high_salary(salary):
        return salary > 100000

        


employee1 = Employee("amir", 4000)

employee1.give_raise(1000)
print(employee1.salary)

print(Employee.is_high_salary(120000))
employee2 = Employee.from_monthly_salary("John", 10000)
print(employee2.name, employee2.salary)

print(Employee.is_high_salary(employee2.salary))