class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        print("Insert coins.")
        num_quarters = int(input("how many quarters?: "))
        num_dimes = int(input("how many dimes?: "))
        num_nickels = int(input("how many nickels?: "))
        num_pennies = int(input("how many pennies?: "))

        total = (num_quarters * 0.25) + (num_dimes * 0.10) + (num_nickels * 0.05) + (num_pennies * 0.01)

        return round(total, 2)

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if coins < cost:
            print("Sorry, insufficient funds.")
            return False
        elif coins > cost:
            change = round(coins - cost, 2)
            print(f"Here is ${change:.2f} in change.")
        return True

