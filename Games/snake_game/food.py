from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.color("blue")
        self.speed("fastest")
        x_dot=random.randint(-250,250)
        y_dot=random.randint(-250,250)
        self.goto(x_dot,y_dot)
        self.pendown()
    
    
    def refresh(self):
         x_dot=random.randint(-250,250)
         y_dot=random.randint(-250,250)
         self.penup()
         self.goto(x_dot,y_dot)

        