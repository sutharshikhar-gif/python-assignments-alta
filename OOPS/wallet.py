class Wallet:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def add_funds(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Added {amount}. New balance: {self.balance}"
        else:
            return "Invalid amount. Please enter a positive value."

    def spend_funds(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Spent {amount}. New balance: {self.balance}"
        else:
            return "Invalid spending amount."

    def display_wallet_info(self):
        print(f"Wallet Name: {self.name}")
        print(f"Balance: {self.balance}")


name = input("Enter wallet name: ")
balance = float(input("Enter initial balance: "))
wallet = Wallet(name, balance)
print("Choose an operation:")
print("1. Display wallet information")
print("2. Add funds")
print("3. Spend funds") 

p = int(input("Enter your choice (1-3): "))
if(p==1):
    wallet.display_wallet_info()

elif(p==2):
    amount = float(input("Enter the amount to add: "))
    print(wallet.add_funds(amount))

elif(p==3):
    amount = float(input("Enter the amount to spend: "))
    print(wallet.spend_funds(amount))

else:
    print("Invalid choice. Please select a valid option.")
        










