class BankAccount:

    bank_title = "Bank of Python"

    def __init__(self, customer_name, current_balance, minimum_balance):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance

    def deposit(self, amount):
        self.current_balance += amount
        print(f"{amount}$ has been deposited. Your new balance is : {self.current_balance}")

    def withdraw(self, amount):
        if self.current_balance - amount < self.minimum_balance:
            print(f"Withdrawal of {amount}$ has failed, insufficient funds.")
        else:
            self.current_balance -= amount
            print(f"{amount} has been withdrawn. Your new balance is : {self.current_balance}")

    def print_customer_information(self):
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer Name: {self.customer_name}")
        print(f"Current Balance: {self.current_balance}$")
        print(f"Minimum Balance Needed: {self.minimum_balance}$")


acc1 = BankAccount("Ethan", 2000, 50)
acc1.deposit(250)
acc1.withdraw(100)
acc1.withdraw(2150)
acc1.print_customer_information()

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

acc2 = BankAccount("Jasmine", 500, 1)
acc2.deposit(100)
acc2.withdraw(500)
acc2.withdraw(99)
acc2.withdraw(1)
acc2.print_customer_information()