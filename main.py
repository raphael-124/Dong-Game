import time
from tkinter import TclError
from turtle import Screen

from settings import FIELD_WIDTH, FIELD_HEIGHT, WALL_EDGE, GOAL_X, PADDLE_X, PADDLE_LIMIT, BALL_SPEEDS
from walls import Walls
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

# Screen setup
screen = Screen()
screen.bgcolor("black")
screen.setup(width=FIELD_WIDTH, height=FIELD_HEIGHT)
screen.title("Pong Game")
screen.tracer(0)

# Settings
def ask(title, prompt, valid, default):
    """Ask until the answer is valid. Cancelling the dialog uses the default."""
    answer = screen.textinput(title, prompt)
    if answer is None:
        return default
    answer = answer.lower()
    while answer not in valid:
        answer = screen.textinput("Invalid Input", f"Please enter one of: {', '.join(valid)}")
        if answer is None:
            return default
        answer = answer.lower()
    return answer

ball_speed = ask("Ball Speed", "Choose ball speed (fast/medium/slow): ", ["fast", "medium", "slow"], "medium")
control_mode = ask("Controls", "Choose controls - keys / mouse / ai: ", ["keys", "mouse", "ai"], "keys")
paddle_movement = "hold"
if control_mode == "keys":
    paddle_movement = ask("Paddle Movement", "Choose paddle movement (hold/press): ", ["hold", "press"], "hold")
match_minutes = ask("Match Time", "Match length in minutes (1/2/3): ", ["1", "2", "3"], "2")
match_seconds = int(match_minutes) * 60

# Draw the arena first so it stays behind everything else
walls = Walls()

# Create paddles and ball
r_paddle = Paddle((PADDLE_X, 0))
l_paddle = Paddle((-PADDLE_X, 0))
ball = Ball()
scoreboard = Scoreboard(match_seconds)

# Set initial ball speed based on user choice
ball.x_move = BALL_SPEEDS[ball_speed]
ball.y_move = BALL_SPEEDS[ball_speed]

# Keyboard / mouse bindings
screen.listen()
if control_mode == "keys" and paddle_movement == "press":
    # Move continuously while the key is held, stop on release
    screen.onkeypress(r_paddle.start_moving_up, "Up")
    screen.onkeyrelease(r_paddle.stop_moving, "Up")
    screen.onkeypress(r_paddle.start_moving_down, "Down")
    screen.onkeyrelease(r_paddle.stop_moving, "Down")
    screen.onkeypress(l_paddle.start_moving_up, "w")
    screen.onkeyrelease(l_paddle.stop_moving, "w")
    screen.onkeypress(l_paddle.start_moving_down, "s")
    screen.onkeyrelease(l_paddle.stop_moving, "s")
elif control_mode == "keys":  # hold
    screen.onkey(r_paddle.go_up, "Up")
    screen.onkey(r_paddle.go_down, "Down")
    screen.onkey(l_paddle.go_up, "w")
    screen.onkey(l_paddle.go_down, "s")
else:
    # mouse or ai: the right paddle is handled by the computer,
    # you move the left paddle smoothly with W/S
    screen.onkeypress(l_paddle.start_moving_up, "w")
    screen.onkeyrelease(l_paddle.stop_moving, "w")
    screen.onkeypress(l_paddle.start_moving_down, "s")
    screen.onkeyrelease(l_paddle.stop_moving, "s")

def follow_mouse(event):
    """Move the right paddle to the mouse height."""
    y = screen.window_height() / 2 - event.y
    r_paddle.goto(r_paddle.xcor(), max(-PADDLE_LIMIT, min(PADDLE_LIMIT, y)))

if control_mode == "mouse":
    screen.getcanvas().bind("<Motion>", follow_mouse)

def ai_move():
    """Right paddle chases the ball when it is coming, else returns to the middle."""
    target = ball.ycor() if ball.x_move > 0 else 0
    diff = target - r_paddle.ycor()
    if diff > 10:
        r_paddle.go_up()
    elif diff < -10:
        r_paddle.go_down()

game_over = False
match_start = time.monotonic()
try:
    while not game_over:
        scoreboard.set_time(match_seconds - (time.monotonic() - match_start))
        if scoreboard.time_left <= 0:
            game_over = True
            break

        time.sleep(ball.move_speed)
        screen.update()
        ball.move()

        if paddle_movement == "press" or control_mode in ("mouse", "ai"):
            l_paddle.move_continuous()
        if paddle_movement == "press":
            r_paddle.move_continuous()
        if control_mode == "ai":
            ai_move()

        # Detect collision with the visible walls (ball edge touches the wall)
        wall_limit = WALL_EDGE - ball.radius
        if ball.ycor() > wall_limit or ball.ycor() < -wall_limit:
            ball.bounce_y(wall_limit)

        # Detect collision with paddles
        if (ball.distance(r_paddle) < 50 and ball.xcor() > PADDLE_X - 30) or \
           (ball.distance(l_paddle) < 50 and ball.xcor() < -PADDLE_X + 30):
            ball.bounce_x()

        # Detect when right paddle misses
        if ball.xcor() > GOAL_X:
            ball.reset_position()
            scoreboard.l_point()

        # Detect when left paddle misses
        if ball.xcor() < -GOAL_X:
            ball.reset_position()
            scoreboard.r_point()
except TclError:
    window_closed = True  # the window was closed - exit quietly
else:
    window_closed = False

if not window_closed:
    # Show the final result
    left, right = scoreboard.l_score, scoreboard.r_score
    if left > right:
        title = "YOU WIN" if control_mode == "ai" else "LEFT WINS"
    elif right > left:
        title = "YOU LOSE" if control_mode == "ai" else "RIGHT WINS"
    else:
        title = "DRAW"
    scoreboard.show_result(title, f"Final score {left} - {right}  ·  click to close")
    screen.update()
    try:
        screen.exitonclick()
    except TclError:
        pass
