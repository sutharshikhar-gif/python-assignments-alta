# class Employee:
#     #this is a class variable
#     pass
# emp1 = Employee()
# #add info

# emp1.name = "riya"
# emp1.age = 20
# emp1.id = 101

# print(emp1.name)
# print(emp1.age)
# print(emp1.id)

class Employee:
  def __init__(self,salary,email,id,dob):
    self.salary = salary
    self.email = email
    self.id = id
    self.dob = dob

  def display(self):
    print("Salary:", self.salary)
    print("Email:", self.email)
    print("ID:", self.id)
    print("Date of Birth:", self.dob)

emp1 = Employee(20000, "riya@example.com", 101, "1990-01-01")
emp2 = Employee(25000, "sita@example.com", 102, "1992-02-02")
emp3 = Employee(30000, "gita@example.com", 103, "1994-03-03")
emp1.display()
emp2.display()
emp3.display()


class Student:
  def __init__(self, name, course, roll_number):#init is a special method that is called when an object is created
    self.name = name
    self.course = course
    self.roll_number = roll_number  

  def display(self):
    print("Name:", self.name)
    print("Course:", self.course)
    print("Roll Number:", self.roll_number)

student1 = Student("riya", "Computer Science", 101)
student2 = Student("sita", "Mathematics", 102)
student3 = Student("gita", "Physics", 103)
student1.display()
student2.display()
student3.display()

class BankAccount:
  def __init__(self, account_number, account_holder, balance):
    self.account_number = account_number
    self.account_holder = account_holder
    self.balance = balance

  def display(self):
    print("Account Number:", self.account_number)
    print("Account Holder:", self.account_holder)
    print("Balance:", self.balance)

account1 = BankAccount("123456789", "riya", 1000.0)
account2 = BankAccount("987654321", "sita", 2000.0)

account1.display()
account2.display()

account1.balance = 1500.0
account1.display()


