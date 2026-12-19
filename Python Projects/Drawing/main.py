# from turtle import Turtle,Screen
from prettytable import PrettyTable
# timmy = Turtle()
# my_screen=Screen()
# print(timmy)
# timmy.shape('turtle')
# timmy.color('red')
# timmy.forward(100)
# print(my_screen.canvheight)
# my_screen.exitonclick()
table= PrettyTable()
table.add_column("Pokemon name",["pikachu","squirtle","charmander"])
table.add_column("type",["electric","water","fire"])
table.align="l"
print(table)