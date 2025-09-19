from BankAccount import BankAccount


class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit
        print(f"Success, your checking account {self._account_number} has been made!")

    def transfer(self, amount, target_account):
        if amount <= self.transfer_limit:
            if self.withdraw(amount):
                target_account.current_balance += amount
                print(f"Successfully transfered ${amount} to {target_account.customer_name}.")
            else:
                print(f"Sorry {self.customer_name}, transfer failed due to insufficient funds.")
        else:
            print(f"Sorry {self.customer_name}, transfer failed. Amount is over the transfer limit.")

