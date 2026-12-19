from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
mn=Menu()
cof=CoffeeMaker()
mon=MoneyMachine()
power=True

while power:
    #prompt user by asking What would you like? (espresso/latte/cappuccino)
    user_choice=input(f"What drink would you like? {mn.get_items()} ").lower()
    if user_choice=="off":
        power=False
    elif user_choice=="report":
        cof.report()
        mon.report()
        print("_ _ _ _ _ _ _ _ _\n")
    else:
        drink=mn.find_drink(user_choice)
        transaction=float(input(f"The price is {drink.cost} please pay here: "))
        change=transaction-drink.cost
        print(f"Change: {change}")
        #check user input decide if the drink can be made
        if cof.is_resource_sufficient(drink) and change>0:
           transaction=float(input(f"The price is {drink.cost} please pay here: "))
           change=transaction-drink.cost
           print(f"{drink.name.capitalize()} is being made: ")
           cof.make_coffee(drink)

        elif change<0:
            print("Insufficient Funds")
        elif cof.is_resource_sufficient(drink):
            print(f"{drink.name.capitalize()} resources are low")    
        print("_ _ _ _ _ _ _ _ _\n")          
            



#the prompt should display until turned off for the next customer 