class Employee:
    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary

    def display_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.id}")
        print(f"Employee Salary: {self.salary}")

class developer(Employee):    #super keyword is used for calling the parent class constructor, method including its your initialisor
    def __init__(self,name, id,salary,lang):
        #hear we call perent class constructor
        super().__init__(name,id,salary)
        self.lang=lang

    def write_code(self):
        print("Programming language: ",self.lang)
        print(f"{self.name} is developing software")

dev1 = developer("ram","1234","12000","python")

dev1.display_details()
dev1.write_code()

        