from SavingsAccount import SavingsAccount
from CheckingAccount import CheckingAccount

def main():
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