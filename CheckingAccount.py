from BankAccount import BankAccount


class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit

    def transfer(self, amount, target_acount):
        if amount <= transfer_limit:
            if self.withdraw(amount):
                target_acount.deposit(amount)
            else:
                print("Transfer failed, insufficient funds.")
        else:
            print("Transfer failed, amount is over the transfer limit.")

