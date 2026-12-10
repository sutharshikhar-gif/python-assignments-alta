# class Student:
#     def __init__(self):
#         print("This is a constructor method")


# s1 = Student()



# encapsulation :- combines data and methods into a single unit called class. 
# It restricts access to some of the object's components.
#  This is done to prevent the accidental modification of data.


class Student:
    def __init__(self, name,roll_number, course):
        self.name = name 
        self.roll_number = roll_number  
        self.course = course  


    def displayDetails(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Course:", self.course)


student1 = Student("Ram", 101, "Computer Science")
student1.displayDetails()   
student2 = Student("Sita", 102, "Civil Engineering")
student2.displayDetails()       
student3 = Student("Gita", 103, "Mechanical Engineering")
student3.displayDetails()


class percentage:
    def __init__(self,name,python,java,c):
        self.name = name
        self.python = python
        self.java = java
        self.c = c

    def calculate_percentage(self):
        total = self.python + self.java + self.c
        percentage = (total / 300) * 100
        print("Name:", self.name)
        print("Total Marks:", total)
        print("Percentage:", percentage)

s1 = percentage("Ram", 80, 90, 70)
s1.calculate_percentage()   
s2 = percentage("Sita", 85, 75, 95)
s2.calculate_percentage()   
s3 = percentage("Gita", 90, 80, 85)
s3.calculate_percentage()