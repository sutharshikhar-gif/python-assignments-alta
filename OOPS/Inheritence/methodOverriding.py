#method overriding is a feature of polymorphism in which a 
# subclass provides a specific implementation of a method that is already defined in its superclass. 
# The implementation in the subclass overrides the implementation in the superclass.

class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id

    def Show_role(self):
        print(f"{self.name} is an employee.")

class developer(Employee):
    def Show_role(self):
        print(f"{self.name} is a developer.")

class manager(Employee):
    def Show_role(self):
        print(f"{self.name} is a manager.")

employee=Employee("ram",123)
Developer=developer("rakesh",122)
Manager=manager("rajesh",111)

employee.Show_role()
Developer.Show_role()
Manager.Show_role()
