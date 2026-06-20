from turtle import Turtle

class Ball:
    def __init__(self):
        self.ball = Turtle("circle")
        self.ball.color("white")
        self.ball.penup()
        self.y_direction = 10
        self.x_direction = 10
        self.move_speed = 0.1

    def move(self):
        self.ball.goto(self.ball.xcor() + self.x_direction, self.ball.ycor() + self.y_direction)

    def bounce_y(self):
        self.y_direction *= -1

    def bounce_x(self):
        self.x_direction *= -1
        self.move_speed *= 0.9

    def reset_ball(self):
        self.ball.setpos(0,0)
        self.move_speed = 0.1
        self.bounce_x()