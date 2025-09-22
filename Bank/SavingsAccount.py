from BankAccount import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, interest_rate):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.interest_rate = interest_rate
        print(f"Success, your savings account {self._account_number} has been made!")

    def apply_interest(self):
        interest = self.interest_rate * self.current_balance
        self.current_balance += interest

        print(f"Interest of ${interest} applied. {self.customer_name}, your new balance is: ${self.current_balance}")
