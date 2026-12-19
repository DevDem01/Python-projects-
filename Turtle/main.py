from turtle import Turtle, Screen
import random, math

turtle = Turtle()

turtle.color("cyan")
turtle.shape("circle")
screen = Screen()
screen.colormode(255)
turtle.setposition(0, 0)
turtle.speed('fastest')

for i in range(50):
    turtle.pencolor(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    turtle.circle(125)
    turtle.left(i)



screen.exitonclick()
