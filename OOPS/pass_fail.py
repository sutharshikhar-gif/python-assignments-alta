class student:
    def __init__(self, name, python, dsa, maths):
        self.name = name
        self.python = python
        self.dsa = dsa
        self.maths = maths

    def percentage(self):
        total = self.python + self.dsa + self.maths
        percentage = (total / 300) * 100
        return round(percentage, 2)

    def pass_fail(self):
        if self.percentage() >= 40:
            return "Pass"
        else:
            return "Fail"

    def display_result(self):
        print("Name:", self.name)
        print("Total Marks:", self.python + self.dsa + self.maths)
        print("Percentage:", self.percentage())
        print("Result:", self.pass_fail())

s1 = student("Ram", 80, 90, 70)
s1.display_result()

s2 = student("Sita", 42, 35, 15)
s2.display_result()