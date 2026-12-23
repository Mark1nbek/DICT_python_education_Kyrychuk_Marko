class CoffeeMachine:
    RECIPES = {
        "1": (250, 0, 16, 4),
        "2": (350, 75, 20, 7),
        "3": (200, 100, 12, 6),
    }

    def __init__(self, water=400, milk=540, beans=120, cups=9, money=550):
        self.water = water
        self.milk = milk
        self.beans = beans
        self.cups = cups
        self.money = money
        self.state = "main"
        self.print_prompt()

    @property
    def is_running(self):
        return self.state != "off"

    def handle_input(self, raw_input):
        value = raw_input.strip()
        if self.state == "main":
            self._handle_main(value)
        elif self.state == "buy":
            self._handle_buy(value)
        elif self.state == "fill_water":
            self.water += int(value)
            self.state = "fill_milk"
        elif self.state == "fill_milk":
            self.milk += int(value)
            self.state = "fill_beans"
        elif self.state == "fill_beans":
            self.beans += int(value)
            self.state = "fill_cups"
        elif self.state == "fill_cups":
            self.cups += int(value)
            self.state = "main"

        if self.is_running:
            self.print_prompt()

    def _handle_main(self, action):
        if action == "buy":
            self.state = "buy"
        elif action == "fill":
            self.state = "fill_water"
        elif action == "take":
            print(f"I gave you {self.money}")
            self.money = 0
        elif action == "remaining":
            self._print_remaining()
        elif action == "exit":
            self.state = "off"

    def _handle_buy(self, choice):
        if choice in self.RECIPES:
            req_water, req_milk, req_beans, price = self.RECIPES[choice]
            if self.water < req_water:
                print("Sorry, not enough water!")
            elif self.milk < req_milk:
                print("Sorry, not enough milk!")
            elif self.beans < req_beans:
                print("Sorry, not enough coffee beans!")
            elif self.cups < 1:
                print("Sorry, not enough disposable cups!")
            else:
                print("I have enough resources, making you a coffee!")
                self.water -= req_water
                self.milk -= req_milk
                self.beans -= req_beans
                self.cups -= 1
                self.money += price
        self.state = "main"

    def _print_remaining(self):
        print("The coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def print_prompt(self):
        prompts = {
            "main": "Write action (buy, fill, take, remaining, exit):",
            "buy": "What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:",
            "fill_water": "Write how many ml of water do you want to add:",
            "fill_milk": "Write how many ml of milk do you want to add:",
            "fill_beans": "Write how many grams of coffee beans do you want to add:",
            "fill_cups": "Write how many disposable cups of coffee do you want to add:",
        }
        if self.state in prompts:
            print(prompts[self.state])


def main():
    machine = CoffeeMachine()
    while machine.is_running:
        machine.handle_input(input())


if __name__ == "__main__":
    main()
