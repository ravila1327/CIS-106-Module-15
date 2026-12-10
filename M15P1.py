class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        bonus = self.salary * rate
        return bonus


class Manager(Employee):
    def long_term_bonus(self):
        return self.salary * 0.40


def main():
    employee1 = Employee("John", "Smith", 50000)
    employee2 = Employee("Jane", "Brown", 60000)

    manager1 = Manager("Mike", "Jones", 100000)
    manager2 = Manager("Sarah", "Davis", 120000)

    print("Employee 1:", employee1.first_name, employee1.last_name)
    print("Salary:", employee1.salary)
    print("Bonus:", employee1.compute_bonus(0.10))

    print("\nEmployee 2:", employee2.first_name, employee2.last_name)
    print("Salary:", employee2.salary)
    print("Bonus:", employee2.compute_bonus(0.10))

    print("\nManager 1:", manager1.first_name, manager1.last_name)
    print("Salary:", manager1.salary)
    print("Long Term Bonus:", manager1.long_term_bonus())

    print("\nManager 2:", manager2.first_name, manager2.last_name)
    print("Salary:", manager2.salary)
    print("Long Term Bonus:", manager2.long_term_bonus())


main()
