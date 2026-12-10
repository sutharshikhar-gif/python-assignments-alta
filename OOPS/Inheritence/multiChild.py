class Employee:
    def __init__(self,name,id,branch):
        self.name=name
        self.id=id
        self.branch=branch

    def display(self):
        print("name ",self.name)
        print("id : ",self.id)
        print("branch: ",self.branch)

class developer(Employee):
    def __init__(self,name,id,branch,salary):
        super().__init__(name,id,branch)
        self.salary=salary

    def dev(self):
        print("position: developer")
        print(self.name," salary is ",self.salary)

class Manager(Employee):
    def __init__(self,name,id,branch,salary):
            super().__init__(name,id,branch)
            self.salary=salary

    def man(self):
        print("position: manager")
        print(self.name," salary is ",self.salary)

dev1 = developer("ram","1234","Indore",12000)
man1 =Manager("rakesh","1122","Indore",30000)

dev1.display()
dev1.dev()
print()
man1.display()
man1.man()

