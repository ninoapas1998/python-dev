# import another_module
# print(another_module.another_variable)

# from turtle import Turtle, Screen
#
# dionela = Turtle()
# print(dionela)
#
# dionela.shape("turtle")
# dionela.color("coral")
# dionela.forward(100)
# dionela.left(90)
# dionela.forward(100)
# dionela.forward(200)
# dionela.left(-90)
# dionela.forward(100)
#
# my_screen = Screen()
# print(my_screen.canvheight)
#
# my_screen.exitonclick()


# ----------------------------------------

from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Name", ["iShowSpeed", "Kai Cenat", "Mr. Beast"])
table.add_column("Profession", ["Content Creator", "Content Creator", "Content Creator"])
table.align = "l"

print(table)