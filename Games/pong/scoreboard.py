from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.color("white")
        self.penup()
        self.pensize(2.5)
        self.left_score = 0
        self.right_score = 0
        self.update_scoreboard()

    def draw_center_line(self):
        self.setheading(90)
        self.goto(0, -280)
        for _ in range(14):
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(20)

    def update_scoreboard(self):
        self.clear()
        self.draw_center_line()
        self.goto(-60, 250)
        self.write(
            str(self.left_score),
            align="center",
            font=("Courier", 24, "normal"),
        )
        self.goto(60, 250)
        self.write(
            str(self.right_score),
            align="center",
            font=("Courier", 24, "normal"),
        )

    def increase_left_score(self):
        self.left_score += 1
        self.update_scoreboard()

    def increase_right_score(self):
        self.right_score += 1
        self.update_scoreboard()
    