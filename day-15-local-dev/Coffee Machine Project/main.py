from subprocess import check_output

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def is_resource_ingredients(order_ingredients):
    """Returns True when order can be made, False if ingredients are insufficient"""
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Es tut mir leid, es gibt nicht genug {item}.") # Sorry, there is not enough water.
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Bitte Münzen einwerfen.") # Please insert coins.
    total = int(input("Wie viele Vierteldollar? ")) * 0.25 # How many quarters?
    total += int(input("Wie viele Dimes? ")) * 0.1 # How many dimes?
    total += int(input("Wie viele Nickels? ")) * 0.05 # How many nickles?
    total += int(input("Wie viele Pennys? ")) * 0.01 # How many pennies?
    return total

def is_transaction_successful(money_received, drink_cost):
    """Returns True when transaction is successful, False if money is insufficient"""
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Hier sind €{change} in Wechselgeld.") # Here is €____ in change.
        global profit
        profit += drink_cost
        return True
    else:
        print("Es tut mir leid, das ist nicht genug Geld. Geld zurückerstattet!") # Sorry, that's not enough money. Money refunded!
        return False

def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Hier ist Ihr {drink_name}.") # Here is your


def get_valid_choice():
    """Keep asking until a valid input is entered"""
    while True:
        choice = input("Was möchten Sie? (espresso/latte/cappuccino): ").lower()

        if choice in MENU or choice in ["off", "report"]:
            return choice
        else:
            print("Ungültige Auswahl. Bitte erneut eingeben.")

is_on = True

try:
    while is_on:
        choice = get_valid_choice()

        if choice == "off":
            print("Maschine wird ausgeschaltet. Auf Wiedersehen!")
            is_on = False

        elif choice == "report":
            print(f"Water: {resources['water']}ml")
            print(f"Milk: {resources['milk']}ml")
            print(f"Coffee: {resources['coffee']}g")
            print(f"Money: €{profit}")

        else:
            drink = MENU[choice]
            if is_resource_ingredients(drink["ingredients"]):
                payment = process_coins()
                if is_transaction_successful(payment, drink["cost"]):
                    make_coffee(choice, drink["ingredients"])

except KeyboardInterrupt:
    print("Maschine manuell gestoppt. Auf Wiedersehen!")