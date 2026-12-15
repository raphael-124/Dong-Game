from turtle import Turtle
import math

from settings import SCORE_X, SCORE_Y

SCORE_FONT = ("Courier", 32, "normal")
TIMER_FONT = ("Courier", 16, "normal")
RESULT_FONT = ("Courier", 32, "bold")
DETAIL_FONT = ("Courier", 14, "normal")


class Scoreboard(Turtle):
    def __init__(self, match_seconds):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.time_left = match_seconds
        self.shown_second = math.ceil(match_seconds)
        self.update_scoreboard()

    def format_time(self):
        total = max(0, math.ceil(self.time_left))
        return f"{total // 60:02d}:{total % 60:02d}"

    def update_scoreboard(self):
        self.clear()
        self.goto(-SCORE_X, SCORE_Y)
        self.write(self.l_score, align="center", font=SCORE_FONT)
        self.goto(SCORE_X, SCORE_Y)
        self.write(self.r_score, align="center", font=SCORE_FONT)
        self.goto(0, SCORE_Y)
        self.color("#9a9a9a")
        self.write(self.format_time(), align="center", font=TIMER_FONT)
        self.color("white")

    def set_time(self, seconds_left):
        """Update the countdown - only redraws when the displayed second changes."""
        self.time_left = max(0, seconds_left)
        second = math.ceil(self.time_left)
        if second != self.shown_second:
            self.shown_second = second
            self.update_scoreboard()

    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()

    def show_result(self, title, subtitle):
        self.goto(0, 20)
        self.color("#3ddc84")
        self.write(title, align="center", font=RESULT_FONT)
        self.goto(0, -30)
        self.color("white")
        self.write(subtitle, align="center", font=DETAIL_FONT)
