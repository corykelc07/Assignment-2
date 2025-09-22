
class SandwichMaker:
    def __init__(self, resources):
        self.resources = resources

    def check_resources(self, ingredients):
        """Returns True when order can be made, False if ingredients are insufficient."""
        for item, amount in ingredients.items():
            if item not in self.resources:
                return False
            if amount > self.resources[item]:
                print(f"Sorry there is not enough {item}")
                return False
        return True

    def make_sandwich(self, sandwich_size, order_ingredients):
        print(f"Making a sandwich in size {sandwich_size}.")
        for item, amount in order_ingredients.items():
            self.resources[item] -= amount