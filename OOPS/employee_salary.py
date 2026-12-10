class Employee:
    def __init__(self,name,base,bonus):
        self.name = name
        self.base = base
        self.bonus = bonus

    def calculate_salary(self):
        return self.base + self.bonus

    def display_salary(self):
        print("Name:", self.name)
        print("Base Salary:", self.base)
        print("Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())


e1 = Employee("Ram", 50000, 10000)
e1.display_salary()
