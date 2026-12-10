class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id

    def display_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.id}")

class developer(Employee):
    def Write_code(self):
        print(self.name + " is writing code.")


dev1 = developer("Alice", 101)
dev1.display_details()
dev1.Write_code()