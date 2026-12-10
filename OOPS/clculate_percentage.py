class Percentage:
    def __init__(self, name, python, dsa, maths):
        self.name = name
        self.python = python
        self.dsa = dsa
        self.maths = maths

    def calculate_total(self):
        total = self.python + self.dsa + self.maths
        return total
    def calculatepercentage(self):
        total = self.calculate_total()
        percentage = (total / 300) * 100
        return round(percentage, 2)

    def calculate_percentage(self):
        
        print("Name:", self.name)
        print("Total Marks:",self.calculate_total())
        print("Percentage:", self.calculatepercentage())


s1 = Percentage("Ram", 80, 90, 70)
s1.calculate_percentage()   