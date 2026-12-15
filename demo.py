"""Plays an AI vs AI match in real time - used for recording the demo video.

Usage: DISPLAY=:0 /usr/bin/python3 demo.py [seconds]
"""
import sys
import time

from turtle import Screen
from settings import FIELD_WIDTH, FIELD_HEIGHT, WALL_EDGE, GOAL_X, PADDLE_X
from walls import Walls
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 30
match_seconds = int(seconds)

screen = Screen()
screen.bgcolor("black")
screen.setup(width=FIELD_WIDTH, height=FIELD_HEIGHT)
screen.title("Pong Demo")
screen.tracer(0)

walls = Walls()
r_paddle = Paddle((PADDLE_X, 0))
l_paddle = Paddle((-PADDLE_X, 0))
ball = Ball()
scoreboard = Scoreboard(match_seconds)


def ai(paddle, direction):
    """Chase the ball when it is coming, else drift back to the middle."""
    going_toward = ball.x_move > 0 if direction > 0 else ball.x_move < 0
    target = ball.ycor() if going_toward else 0
    diff = target - paddle.ycor()
    if diff > 10:
        paddle.go_up()
    elif diff < -10:
        paddle.go_down()


start = time.monotonic()
try:
    while time.monotonic() - start < seconds:
        frame_start = time.monotonic()
        screen.update()
        ball.move()
        ai(r_paddle, 1)
        ai(l_paddle, -1)

        wall_limit = WALL_EDGE - ball.radius
        if ball.ycor() > wall_limit or ball.ycor() < -wall_limit:
            ball.bounce_y(wall_limit)

        if (ball.distance(r_paddle) < 50 and ball.xcor() > PADDLE_X - 30) or \
           (ball.distance(l_paddle) < 50 and ball.xcor() < -PADDLE_X + 30):
            ball.bounce_x()

        if ball.xcor() > GOAL_X:
            ball.reset_position()
            scoreboard.l_point()
        if ball.xcor() < -GOAL_X:
            ball.reset_position()
            scoreboard.r_point()

        scoreboard.set_time(match_seconds - (time.monotonic() - start))
        elapsed = time.monotonic() - frame_start
        time.sleep(max(0, ball.move_speed - elapsed))
except Exception:
    pass  # window closed
