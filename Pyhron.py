class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return f"{self.name}, {self.age} лет, зарплата {self.salary}"


class Department:
    def __init__(self, emp1, emp2):
        self.emp1 = emp1
        self.emp2 = emp2

    def total_salary(self):
        return self.emp1.salary + self.emp2.salary

    def show_employees(self):
        print("Сотрудники отдела:")
        print(self.emp1)
        print(self.emp2)


# Пример использования
e1 = Employee("Иван", 30, 50000)
e2 = Employee("Петр", 25, 45000)

dept = Department(e1, e2)

dept.show_employees()
print("Общая зарплата:", dept.total_salary())