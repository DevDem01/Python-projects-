from turtle import Turtle
SHAPE="square"
COLOR="white"
POSITION1=(350,0)
POSITION2=(-350,0)

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.color(COLOR)
        self.shape(SHAPE)
        self.penup()
        self.shapesize(5,1)
        self.teleport(*position)
         
    def move_up(self):
        self.sety(self.ycor() + 20)

    def move_down(self):
        self.sety(self.ycor() - 20)

         



