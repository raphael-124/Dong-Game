from turtle import Turtle
import random

BALL_RADIUS = 10
MIN_MOVE_SPEED = 0.03


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.radius = BALL_RADIUS
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self, limit):
        # Snap back to the wall's inner edge so the ball never sinks into it,
        # no matter how big a step it took.
        self.sety(max(-limit, min(limit, self.ycor())))
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed = max(self.move_speed * 0.9, MIN_MOVE_SPEED)  # Increase speed after each paddle hit, capped

    def reset_position(self):
        self.goto(0, 0)
        self.move_speed = 0.1
        self.y_move = abs(self.y_move) * random.choice((-1, 1))  # Random serve direction
        self.x_move *= -1  # Serve toward the other side (bounce_x would also speed the ball up)
