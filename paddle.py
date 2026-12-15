from turtle import Turtle

from settings import PADDLE_LIMIT, PADDLE_SPEED


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)
        self.move_speed = PADDLE_SPEED
        self.moving_up = False
        self.moving_down = False

    def go_up(self):
        # Clamp so the paddle stops exactly at the wall.
        self.goto(self.xcor(), min(self.ycor() + self.move_speed, PADDLE_LIMIT))

    def go_down(self):
        self.goto(self.xcor(), max(self.ycor() - self.move_speed, -PADDLE_LIMIT))

    def move_continuous(self):
        if self.moving_up:
            self.go_up()
        elif self.moving_down:
            self.go_down()

    def start_moving_up(self):
        self.moving_up = True
        self.moving_down = False

    def start_moving_down(self):
        self.moving_up = False
        self.moving_down = True

    def stop_moving(self):
        self.moving_up = False
        self.moving_down = False
