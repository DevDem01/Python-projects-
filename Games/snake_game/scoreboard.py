from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.penup()
        self.goto(0,250)
        self.color("white")
        self.hideturtle()

    def increase_score(self):
        self.score+=1

    def update(self):
       self.clear()
       self.write(f"Score: {self.score}",False,"center",("Arial",24,"normal"))

    def game_over(self):
       self.clear()
       self.write(f"Game Over {self.score}",False,"center",("Arial",24,"normal"))

