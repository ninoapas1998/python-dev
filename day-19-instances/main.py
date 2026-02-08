import turtle
from turtle import Turtle, Screen
import random

# tim_dionela = Turtle()
# screen = Screen()
#
# def move_forward():
#     tim_dionela.forward(10)
#
# def move_backward():
#     tim_dionela.backward(10)
#
# def move_left():
#     new_heading = tim_dionela.heading() + 50
#     tim_dionela.setheading(new_heading)
#
# def move_right():
#     new_heading = tim_dionela.heading() - 50
#     tim_dionela.setheading(new_heading)
#
# def clear_screen():
#     tim_dionela.clear()
#     tim_dionela.penup()
#     tim_dionela.home()
#     tim_dionela.pendown()
#
# screen.listen()
# screen.onkey(move_forward, "w")
# screen.onkey(move_left, "a")
# screen.onkey(move_backward, "s")
# screen.onkey(move_right, "d")
# screen.onkey(clear_screen, "c")
# screen.exitonclick()

##########################

is_race_on = False
screen = Screen()
screen.setup(width=1024, height=512)

user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? (Please input color)")
colors = ["red", "blue", "green", "blue", "purple", "pink"]
y_position = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 5):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-500, y=y_position[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 512:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"Congratulations, {winning_color}! You are the world champion!")
            else:
                print(f"You lose, {winning_color}! Please bet again!")
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

screen.exitonclick()