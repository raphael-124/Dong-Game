"""Plays an AI vs AI match and saves every frame as EPS for the demo video.

Usage: DISPLAY=:0 /usr/bin/python3 demo.py [frames]
"""
import os
import sys

from turtle import Screen
from walls import Walls, WALL_EDGE, GOAL_X
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

OUT_DIR = "/tmp/opencode/demo_frames"
MATCH_SECONDS = 25
FRAME_SECONDS = 0.1  # game time per captured frame

frames_wanted = int(sys.argv[1]) if len(sys.argv) > 1 else 250
os.makedirs(OUT_DIR, exist_ok=True)

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Demo")
screen.tracer(0)

walls = Walls()
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard(MATCH_SECONDS)


def ai(paddle, direction):
    """Chase the ball when it is coming, else drift back to the middle."""
    going_toward = ball.x_move > 0 if direction > 0 else ball.x_move < 0
    target = ball.ycor() if going_toward else 0
    diff = target - paddle.ycor()
    if diff > 10:
        paddle.go_up()
    elif diff < -10:
        paddle.go_down()


for frame in range(frames_wanted):
    screen.update()
    canvas = screen.getcanvas()
    # export exactly the game field (800x600, centered on the canvas)
    x0 = max(0, (canvas.winfo_width() - 800) // 2)
    y0 = max(0, (canvas.winfo_height() - 600) // 2)
    with open(f"{OUT_DIR}/frame_{frame:04d}.eps", "w") as f:
        f.write(canvas.postscript(
            colormode="color", x=x0, y=y0, width=800, height=600,
        ))

    ball.move()
    ai(r_paddle, 1)
    ai(l_paddle, -1)

    wall_limit = WALL_EDGE - ball.radius
    if ball.ycor() > wall_limit or ball.ycor() < -wall_limit:
        ball.bounce_y(wall_limit)

    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or \
       (ball.distance(l_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    if ball.xcor() > GOAL_X:
        ball.reset_position()
        scoreboard.l_point()
    if ball.xcor() < -GOAL_X:
        ball.reset_position()
        scoreboard.r_point()

    scoreboard.set_time(MATCH_SECONDS - (frame + 1) * FRAME_SECONDS)

print(f"Captured {frames_wanted} frames in {OUT_DIR}")
screen.bye()
