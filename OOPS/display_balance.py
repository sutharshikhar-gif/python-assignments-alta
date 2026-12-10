class Bank:
    def __init__(self, name, ac_no, balance):
        self.name = name
        self.ac_no = ac_no
        self.balance = balance

    def display_balance(self):
        print("Name:", self.name)
        print("Account Number:", self.ac_no)
        print("Balance:", self.balance)

b1 = Bank("Ram", 101, 5000)
b1.display_balance()