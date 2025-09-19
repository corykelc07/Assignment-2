class BankAccount:

    bank_title = "Bank of Python"

    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance
        self._account_number = account_number
        self.__routing_number = routing_number

    def deposit(self, amount):
        self.current_balance += amount
        print(f"${amount} has been deposited. {self.customer_name}, your new balance is : ${self.current_balance}")

    def withdraw(self, amount):
        if self.current_balance - amount < self.minimum_balance:
            print(f"Sorry {self.customer_name}! Withdrawal of ${amount} has failed, insufficient funds.")
            return False
        else:
            self.current_balance -= amount
            print(f"${amount} has been withdrawn. {self.customer_name}, your new balance is : ${self.current_balance}")
            return True

    def print_customer_information(self):
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer Name: {self.customer_name}")
        if hasattr(self, 'interest_rate'):
            print("Account Type: Savings")
            print(f"Interest Rate: {self.interest_rate}")
        else:
            print("Account Type: Checking")
            print(f"Transfer Limit: ${self.transfer_limit}")
        print(f"Current Balance: ${self.current_balance}")
        print(f"Minimum Balance Needed: ${self.minimum_balance}")
        print("---------------")
