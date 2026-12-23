from turtle import Screen
from paddle import Paddle
from ball import Ball, WALL_LIMIT, X_LIMIT
from scoreboard import Scoreboard
import paddle
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.bgcolor("black")
screen.tracer(0)
paddle1 = Paddle(paddle.POSITION1)
paddle2 = Paddle(paddle.POSITION2)
ball = Ball()
score=Scoreboard()
screen.onkeypress(paddle1.move_up, "Up")
screen.onkeypress(paddle1.move_down, "Down")
screen.listen()
game = True
while game:
    screen.update()
    time.sleep(0.1)
    screen.onkeypress(paddle1.move_up, "Up")
    screen.onkeypress(paddle1.move_down, "Down")
    screen.onkeypress(paddle2.move_up, "w")
    screen.onkeypress(paddle2.move_down, "s")
    ball.move()

    if ball.ycor() >= WALL_LIMIT:
        ball.upper_wall()
    elif ball.ycor() <= -WALL_LIMIT:
        ball.lower_wall()

    # Detect collision with paddles
    if ball.distance(paddle1) < 50 and ball.xcor() > 320:
        ball.hit_paddle_right()
        ball.update_speed()

    elif ball.distance(paddle2) < 50 and ball.xcor() < -320:
        ball.hit_paddle_left()
        ball.update_speed()

    # Detect if the ball goes out of bounds
    if ball.xcor() > X_LIMIT:
        ball.reset(-1)
        score.increase_left_score()
        ball.reset_speed()
    elif ball.xcor() < -X_LIMIT:
        ball.reset(1)
        score.increase_right_score()
        ball.reset_speed()

screen.exitonclick()
