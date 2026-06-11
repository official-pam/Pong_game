from turtle import Turtle


class Ball(Turtle):
    """
    The Ball moves around the screen and bounces off walls and paddles.

    Key concept here: the ball has its own x and y SPEED values (called dx and dy).
    Every game tick, we add dx to x and dy to y — that's what makes it move.
    To make it bounce, we just FLIP the sign of dx or dy (positive becomes negative
    and vice versa), which reverses the direction.
    """

    def __init__(self):
        super().__init__()

        self.shape("circle")
        self.color("white")
        self.penup()
        self.speed("fastest")

        # dx = how many pixels the ball moves horizontally each tick
        # dy = how many pixels the ball moves vertically each tick
        # Starting positive means it moves RIGHT and UP to begin with
        self.dx = 1  # horizontal speed  (positive = right, negative = left)
        self.dy = 1  # vertical speed    (positive = up,    negative = down)

        # move_speed controls how fast the ball travels overall.
        # We'll increase this every time it hits a paddle to make the game harder.
        self.move_speed = 0.1

    def move(self):
        """
        Moves the ball by dx pixels horizontally and dy pixels vertically.
        Called every game tick inside the while loop in main.py.
        """
        new_x = self.xcor() + self.dx   # new horizontal position
        new_y = self.ycor() + self.dy   # new vertical position
        self.goto(new_x, new_y)

    def bounce_y(self):
        """
        Reverses the vertical direction — used when the ball hits the top or bottom wall.
        Flipping dy from positive to negative (or vice versa) is all it takes.
        Example: dy was 1 (going up) → becomes -1 (now going down)
        """
        self.dy *= -1

    def bounce_x(self):
        """
        Reverses the horizontal direction — used when the ball hits a paddle.
        Also speeds up the ball slightly so the game gets harder over time.
        """
        self.dx *= -1
        # Decrease move_speed so the time.sleep() in main.py sleeps LESS
        # = the loop runs faster = the ball moves faster
        self.move_speed *= 0.9

    def reset_position(self):
        """
        Called when a player misses the ball and the other scores a point.
        Sends the ball back to the centre and reverses its horizontal direction
        so it goes towards the player who just scored (fair restart).
        The speed also resets to the starting value.
        """
        self.goto(0, 0)         # back to centre of screen
        self.move_speed = 0.1   # reset speed to starting pace
        self.bounce_x()         # flip direction so it heads the other way
