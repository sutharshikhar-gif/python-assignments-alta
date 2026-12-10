class BankAccount:
    def __init__(self,account_holder,account_number,balance,amount ):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.amount = amount

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def display_account_info(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
        
        

amount = float(input("Enter the amount to deposit: "))
if(amount <= 0):
    print("Invalid amount. Please enter a positive value.")
else:
    account = BankAccount("John Doe", "123456789", 1000.0, amount)
    account.deposit(amount)
    account.display_account_info()

