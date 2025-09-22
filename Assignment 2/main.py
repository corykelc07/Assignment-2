import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_machine = SandwichMaker(resources)
cashier_worker = Cashier()




def main():
    ###  write the rest of the codes ###
    is_on = True

    while is_on:
        choice = input(
            "What size of sandwich would you like? (small/medium/large), "
            "type 'report' to view available resources, or 'off' to exit: "
        ).lower()

        if choice == "off":
            is_on = False
        elif choice == "report":
            print(f"Bread: {sandwich_machine.resources['bread']} slices")
            print(f"Ham: {sandwich_machine.resources['ham']} slices")
            print(f"Cheese: {sandwich_machine.resources['cheese']} ounces")
        elif choice in recipes:
            sandwich = recipes[choice]

            if sandwich_machine.check_resources(sandwich["ingredients"]):
                payment = cashier_worker.process_coins()
                if cashier_worker.transaction_result(payment, sandwich["cost"]):
                    print(f"Here is your {choice} sandwich. Please enjoy!")
                    sandwich_machine.make_sandwich(choice, sandwich["ingredients"])
        else:
            print("Invalid option. Please choose small, medium, large, report, or off.")

if __name__=="__main__":
    main()
