from turtle import Turtle

FONT = ("Courier", 60, "normal")


class Scoreboard(Turtle):
    """
    Manages and displays the score for both players.
    Left player score on the left, right player score on the right.

    This is very similar to the Snake scoreboard — Turtle inheritance,
    write() for text, clear() to erase and rewrite.
    """

    def __init__(self):
        super().__init__()

        self.color("white")
        self.penup()
        self.hideturtle()       # hide the turtle arrow, we only want the text

        # Each player has their own score counter starting at 0
        self.l_score = 0        # left player score
        self.r_score = 0        # right player score

        self.update_scoreboard()

    def update_scoreboard(self):
        """
        Clears the screen and rewrites both scores.
        Left score sits at (-100, 200), right score at (100, 200).
        """
        self.clear()

        # Write left player's score on the left side
        self.goto(-100, 200)
        self.write(self.l_score, align="center", font=FONT)

        # Write right player's score on the right side
        self.goto(100, 200)
        self.write(self.r_score, align="center", font=FONT)

    def l_point(self):
        """Left player scored — increase their count and refresh the display."""
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        """Right player scored — increase their count and refresh the display."""
        self.r_score += 1
        self.update_scoreboard()
