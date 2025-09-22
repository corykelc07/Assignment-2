from SavingsAccount import SavingsAccount
from CheckingAccount import CheckingAccount

def main():
    #Savings accounts
    print("---------Savings info---------")
    savings1 = SavingsAccount("Ethan", 2000, 25, 1234, 283020, 0.05)
    savings2 = SavingsAccount("Cory", 1200, 25, 5678, 283020, 0.03)

    savings1.apply_interest()
    savings2.apply_interest()
    savings1.withdraw(200)
    savings1.withdraw(2500)
    savings2.deposit(300)
    print("\n")


    #Checking accounts
    print("---------Checking info---------")
    check1 = CheckingAccount("Ethan", 480, 1, 9012, 283020, 450)
    check2 = CheckingAccount("Cory", 600, 1, 3456, 283020, 300)

    check1.withdraw(100)
    check1.withdraw(380)
    check2.deposit(50)
    check2.transfer(150, savings2)
    check2.transfer(350, savings2)
    check1.transfer(400, savings1)
    print("\n")

    print("---------Account info---------")

    savings1.print_customer_information()
    check1.print_customer_information()
    savings2.print_customer_information()
    check2.print_customer_information()



if __name__ == "__main__":
    main()