from menu import Menu,MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
a = Menu()
b = CoffeeMaker()
c = MoneyMachine()
is_on = True
while is_on:
    option = a.get_items()
    ask = input(f"What would you like to have? ({option})").lower()
    if ask == 'off':
        is_on = False
    elif ask == 'report':
        CoffeeMaker.report()
        MoneyMachine.report()
    else:
        drink = a.find_drink(ask)
        if b.is_resource_sufficient(drink) and c.make_payment(drink.cost):
            b.make_coffee(drink)
