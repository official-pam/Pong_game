import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

# ─────────────────────────────────────────────
#  SCREEN SETUP
# ─────────────────────────────────────────────

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)   # wider than Snake — Pong needs the horizontal space
screen.title("🏓 Pong Game")
screen.tracer(0)
# tracer(0) reminder: turns OFF auto screen updates.
# We manually call screen.update() once per game loop tick for smooth animation.

# ─────────────────────────────────────────────
#  CREATE GAME OBJECTS
# ─────────────────────────────────────────────

# Two paddles — one on each side.
# We pass the starting position into the Paddle class.
# This is why OOP is powerful: ONE class, TWO objects, different positions.
r_paddle = Paddle((350, 0))    # right paddle, x=350 (near right edge)
l_paddle = Paddle((-350, 0))   # left paddle,  x=-350 (near left edge)

ball = Ball()
scoreboard = Scoreboard()

# ─────────────────────────────────────────────
#  KEYBOARD CONTROLS
# ─────────────────────────────────────────────

screen.listen()

# Right paddle — controlled with Up/Down arrow keys
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")

# Left paddle — controlled with W/S keys (classic two-player setup)
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

# ─────────────────────────────────────────────
#  GAME LOOP
# ─────────────────────────────────────────────

game_is_on = True

while game_is_on:

    # time.sleep() uses ball.move_speed instead of a fixed number.
    # As the ball speeds up (move_speed gets smaller), sleep time decreases,
    # so the loop runs more times per second = ball visually moves faster.
    time.sleep(ball.move_speed)

    screen.update()   # manually refresh the screen once per tick
    ball.move()       # move the ball by its dx/dy values

    # ── COLLISION: Top and Bottom Walls ──────────────────────────────────
    # The screen height is 600, so the top/bottom edges are at y=300 and y=-300.
    # We use 280 so the ball bounces before it visually exits the screen.
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()   # flip vertical direction

    # ── COLLISION: Right Paddle ───────────────────────────────────────────
    # distance() checks how far the ball is from the paddle's centre.
    # We also check ball.xcor() > 320 to make sure we only detect the RIGHT paddle
    # (otherwise a ball on the left side of the screen could accidentally trigger this)
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320:
        ball.bounce_x()   # flip horizontal direction (ball goes back left)

    # ── COLLISION: Left Paddle ────────────────────────────────────────────
    # Same logic but for the left paddle — ball must be on the left side (xcor < -320)
    if ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()   # flip horizontal direction (ball goes back right)

    # ── SCORING: Ball Goes Past Right Edge ───────────────────────────────
    # If the ball passes x=380, it's gone past the right paddle — left player scores.
    if ball.xcor() > 380:
        ball.reset_position()   # return ball to centre, flip direction
        scoreboard.l_point()    # left player gets a point

    # ── SCORING: Ball Goes Past Left Edge ────────────────────────────────
    # If the ball passes x=-380, it's gone past the left paddle — right player scores.
    if ball.xcor() < -380:
        ball.reset_position()   # return ball to centre, flip direction
        scoreboard.r_point()    # right player gets a point

# ─────────────────────────────────────────────
#  KEEP WINDOW OPEN
# ─────────────────────────────────────────────

screen.exitonclick()
