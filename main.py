from turtle import Screen, Turtle
from time import sleep

from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_down, "s")
x_direction = 10
y_direction = 10

def detect_collision_with_wall():
    if ball.ball.ycor() >= 280 or ball.ball.ycor() <= -280:
        ball.bounce_y()



game_is_on = True
while game_is_on:
    sleep(ball.move_speed)
    screen.update()
    ball.move()
    print(ball.move_speed)

    detect_collision_with_wall()

    #detect collision with paddle
    if ball.ball.distance(r_paddle.paddle) < 50 and ball.ball.xcor() > 320 or ball.ball.distance(l_paddle.paddle) < 50 and ball.ball.xcor() < -320:
        ball.bounce_x()

    #Detect R paddle misses
    if ball.ball.xcor() > 380:
        ball.reset_ball()
        scoreboard.l_point()

    #Detetc L paddle misses
    if ball.ball.xcor() < -380:
        ball.reset_ball()
        scoreboard.r_point()


screen.exitonclick()