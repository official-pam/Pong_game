from turtle import Turtle


class Paddle(Turtle):
    """
    The Paddle is what each player controls — the vertical bar on either side.
    It inherits from Turtle, just like Food and Scoreboard did in the Snake game.

    Inheritance reminder:
        class Paddle(Turtle) means Paddle IS a Turtle.
        So every Turtle method (goto, color, shape, etc.) works on a Paddle object
        without us having to write them ourselves.
    """

    def __init__(self, position):
        """
        position: a tuple like (350, 0) or (-350, 0) — where to place this paddle.
        We pass the position in from main.py so one class can create BOTH paddles.
        That's the power of OOP — one blueprint, multiple objects with different data.
        """
        super().__init__()          # set up the Turtle part of this object first

        self.shape("square")        # paddles are square turtles...
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        # ^ ...but stretched! stretch_wid=5 makes it 5x taller than wide
        #   so it looks like a rectangle/paddle instead of a square

        self.penup()                # don't draw lines as it moves
        self.speed("fastest")       # instant movement, no animation
        self.goto(position)         # place it at the given (x, y) position

    def go_up(self):
        """
        Moves the paddle up by 20 pixels.
        We get the current y position with ycor() and add 20 to it.
        """
        new_y = self.ycor() + 20    # ycor() returns the current y coordinate
        self.goto(self.xcor(), new_y)
        # xcor() returns current x — we keep x the same, only y changes

    def go_down(self):
        """Moves the paddle down by 20 pixels — same idea but subtracting."""
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)
