import time

class Pizza:
    def __init__(self, name, dough, sauce, toppings, cost):
        self.name = name
        self.dough = dough
        self.sauce = sauce
        self.toppings = toppings
        self.cost = cost

    def prepare(self):
        print(f"Preparing {self.name} with {self.dough} dough, {self.sauce} sauce, and toppings: {', '.join(self.toppings)}")

    def bake(self):
        print(f"Baking {self.name}")

    def cut(self):
        print(f"Cutting {self.name}")

    def box(self):
        print(f"Boxing {self.name}")

class Pepperoni(Pizza):
    def __init__(self):
        super().__init__("Pepperoni Pizza", "regular", "tomato", ["pepperoni", "cheese"], 2890)

class BBQ(Pizza):
    def __init__(self):
        super().__init__("BBQ Pizza", "thick", "bbq", ["chicken", "onions", "cheese"], 2480)

class Seafood(Pizza):
    def __init__(self):
        super().__init__("Seafood Pizza", "thin", "white", ["shrimp", "squid", "cheese"], 3190)

class Order:
    def __init__(self):
        self.pizzas = []

    def add_pizza(self, pizza):
        self.pizzas.append(pizza)

    def total_cost(self):
        return sum(pizza.cost for pizza in self.pizzas)

    def summary(self):
        output = {}
        for pizza in self.pizzas:
            if pizza.name in output:
                output[pizza.name] += 1
            else:
                output[pizza.name] = 1
        return [f"{name} x{count}" for name, count in output.items()]

class Terminal:
    def __init__(self):
        self.menu = {
            1: Pepperoni,
            2: BBQ,
            3: Seafood
        }
        self.order = Order()

    def display_menu(self):
        print("Menu:")
        for number, pizza_cls in self.menu.items():
            print(f"{number}. {pizza_cls().name}")

    def take_order(self):
        while True:
            self.display_menu()
            choice = input("Enter the number of the pizza you want to order (or 'done' to finish): ")
            if choice.lower() == 'done':
                break
            if choice.isdigit() and int(choice) in self.menu:
                pizza_cls = self.menu[int(choice)]
                pizza = pizza_cls()
                self.order.add_pizza(pizza)
                print(f"Added {pizza.name} to your order.")
                print(f"You have ordered {', '.join(self.order.summary())} for total cost: {self.order.total_cost()}")
                print()
            else:
                print("Invalid choice, please try again.")
                print()

    def confirm_order(self):
        print("Your order summary:")
        for pizza_name in self.order.summary():
            print(pizza_name)
        print(f"Total cost: ${self.order.total_cost()}")
        confirm = input("Do you want to confirm the order? (yes/no): ")
        if confirm.lower() == 'yes':
            print("Order confirmed. Preparing your pizzas...")
            print()
            for pizza in self.order.pizzas:
                pizza.prepare()
                time.sleep(1)
                pizza.bake()
                time.sleep(1)
                pizza.cut()
                time.sleep(1)
                pizza.box()
                time.sleep(1)
                print()
            print("Order is ready!")
        else:
            print("Order cancelled.")

    def run(self):
        self.take_order()
        self.confirm_order()

if __name__ == "__main__":
    terminal = Terminal()
    terminal.run()