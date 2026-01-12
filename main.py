from importlib.resources import is_resource
from itertools import dropwhile
import menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
money_machine = MoneyMachine()
money_machine.report()
coffee_maker = CoffeeMaker()
menu = menu.Menu()
is_on = True
while is_on:
    option = menu.get_items()
    choice = input(f"What would you like to do? {option} ")
    if choice == "f":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)




