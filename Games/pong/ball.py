from turtle import Turtle

WALL_LIMIT = 280
X_LIMIT = 380
BASE_SPEED_MULTIPLIER = 1.0
SPEED_INCREMENT = 0.1
MAX_SPEED_MULTIPLIER = 2.0


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 20
        self.y_move = 20
        self.speed_multiplier = BASE_SPEED_MULTIPLIER

    def move(self):
        self.sety(self.ycor() + self.y_move * self.speed_multiplier)
        self.setx(self.xcor() + self.x_move * self.speed_multiplier)
    
    def upper_wall(self):
        self.y_move = -abs(self.y_move)
        self.sety(WALL_LIMIT)
       
    def update_speed(self):
        self.speed_multiplier = min(
            self.speed_multiplier + SPEED_INCREMENT,
            MAX_SPEED_MULTIPLIER,
        )

    def reset_speed(self):
        self.speed_multiplier = BASE_SPEED_MULTIPLIER

    def lower_wall(self):
        self.y_move = abs(self.y_move)
        self.sety(-WALL_LIMIT)

    def hit_paddle_right(self):
        self.x_move= -abs(self.x_move) 
    
    def hit_paddle_left(self):
        self.x_move= abs(self.x_move) 

    def reset(self, direction):
        self.home()
        self.x_move = abs(self.x_move) * direction
        self.y_move = 20