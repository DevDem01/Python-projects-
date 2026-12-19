from turtle import Turtle, Screen
import random

# import colorgram

# colors=colorgram.extract('image.jpg',30)
# rgb_colors=[]
# for color in colors:
#        r=color.rgb.r
#        g=color.rgb.g
#        b=color.rgb.b
#        new_color=(r,g,b)
#        rgb_colors.append(new_color)
color = [
    (242, 230, 236),
    (49, 104, 158),
    (207, 151, 182),
    (226, 207, 135),
    (187, 66, 39),
    (229, 234, 242),
    (162, 29, 36),
    (29, 28, 69),
    (232, 240, 234),
    (36, 79, 40),
    (28, 67, 32),
    (143, 161, 183),
    (168, 43, 50),
    (76, 104, 77),
    (151, 30, 27),
    (150, 169, 152),
    (193, 93, 76),
    (219, 172, 193),
    (229, 174, 165),
    (181, 96, 102),
    (105, 125, 159),
    (51, 51, 88),
    (180, 189, 210),
    (65, 34, 20),
    (113, 138, 114),
    (181, 199, 183),
    (67, 24, 39),
]

#
# Create the turtle
t = Turtle()
# open the screen
screen = Screen()
screen.colormode(255)
positionx = -255
positiony = -255


# choosing the random color
def choose_color(list):
    return tuple(random.choice(list))


# printing the dotted line
def dotted_line():
    for i in range(10):
        current_color = choose_color(color)
        # draw the first dot
        t.dot("15", current_color)
        # move the dot forward 20 px
        t.penup()
        t.forward(50)
        t.pendown()


# moving to the correct coordinate
def position():
    global positionx
    global positiony
    t.penup()
    positiony += 50
    t.goto(positionx, positiony)
    t.pendown()



def hirst_painting(size):
    global positionx,positiony
    t.penup()
    t.goto(positionx,positiony)
    t.pendown()
    for i in range(size):
        dotted_line()
        position()


def main():
    hirst_painting(10)
    t.hideturtle()

main()
screen.exitonclick()
