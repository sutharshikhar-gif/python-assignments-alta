class BankAccount:
    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance: {self.balance}"
        else:
            return "Invalid deposit amount. Please enter a positive value."

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance: {self.balance}"
           

        else:
            return "Invalid withdrawal amount."

    
    def display_account_info(self):
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: {self.balance}")


print("Welcome to the Bank Account Management System")
print("1. Create a new account")
print("2. Exit")

s = int(input("Enter your choice (1-2): "))

if(s==1):
    account_number = input("Enter account number: ")
    account_holder = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    account = BankAccount(account_number, account_holder, balance)
    print("Account created successfully!")

    print("Choose an operation:")
    
    print("1. Display account information")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")
    p = int(input("Enter your choice (1-5): "))
    if(p==1):
       print(account.display_account_info())
    elif(p==2):
        amount = float(input("Enter the amount to deposit: "))
        print(account.deposit(amount))
    elif(p==3):     
        amount = float(input("Enter the amount to withdraw: "))
        print(account.withdraw(amount))
    elif(p==4):
        print("Current balance: ", account.balance)
    elif(p==5):
        print("Exiting the program.")

else:
    print("Exiting the program.")
        