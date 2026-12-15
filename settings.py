"""Game field size and every constant derived from it.

The field is portrait, like a phone screen (9:16). Everything else in the
game is layed out relative to these numbers, so changing the size here is
enough to rescale the whole game.
"""

FIELD_WIDTH = 450
FIELD_HEIGHT = 800

# Walls
WALL_THICKNESS = 20
WALL_EDGE = FIELD_HEIGHT // 2 - WALL_THICKNESS  # inner edge of the top/bottom walls

# Horizontal layout
GOAL_X = FIELD_WIDTH // 2 - WALL_THICKNESS      # where the ball is out of bounds
PADDLE_X = FIELD_WIDTH // 2 - 50                # paddle distance from the middle
PADDLE_LIMIT = WALL_EDGE - 50                   # paddle center limit (paddle is 100 tall)

# Speeds, tuned at 800 wide and scaled to the current field
SCALE = FIELD_WIDTH / 800
BALL_SPEEDS = {
    "slow": max(2, round(5 * SCALE)),
    "medium": max(3, round(10 * SCALE)),
    "fast": max(4, round(15 * SCALE)),
}
PADDLE_SPEED = 20

# Scoreboard layout
SCORE_X = FIELD_WIDTH // 5                     # distance of each score from the middle
SCORE_Y = WALL_EDGE - 60
