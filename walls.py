from turtle import Turtle

from settings import FIELD_WIDTH, WALL_EDGE, WALL_THICKNESS, GOAL_X

WALL_COLOR = "#3ddc84"
GOAL_COLOR = "#6b6b6b"
CENTER_COLOR = "#3a3a3a"


class Walls(Turtle):
    """Draws the visible arena: top/bottom barricades, goal lines and center line."""

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.draw_walls()
        self.draw_goals()
        self.draw_center_line()

    def draw_walls(self):
        """Thick barricade bands whose inner edge is exactly WALL_EDGE."""
        self.pensize(WALL_THICKNESS)
        self.color(WALL_COLOR)
        band_y = WALL_EDGE + WALL_THICKNESS / 2
        half_width = FIELD_WIDTH / 2
        for y in (band_y, -band_y):
            self.goto(-half_width, y)
            self.pendown()
            self.goto(half_width, y)
            self.penup()

    def draw_goals(self):
        """Vertical lines where the ball is out of bounds."""
        self.pensize(2)
        self.color(GOAL_COLOR)
        self.setheading(90)
        for x in (-GOAL_X, GOAL_X):
            self.goto(x, -WALL_EDGE)
            self.pendown()
            self.goto(x, WALL_EDGE)
            self.penup()

    def draw_center_line(self):
        """Classic dashed center line."""
        self.pensize(2)
        self.color(CENTER_COLOR)
        self.goto(0, WALL_EDGE)
        self.setheading(270)
        while self.ycor() > -WALL_EDGE:
            self.penup()
            self.forward(20)
            self.pendown()
            self.forward(20)
        self.penup()
