from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    #displays the current level

    def __init__(self):
        super().__init__()
        self.level = 0
        self.color("black")
        self.penup()
        self.hideturtle()
        self.update()

    def update(self):
        # Draws the level and score of the player
        self.clear()
        self.goto(-210, 240)
        self.write(f"Level {self.level}", align="center", font=FONT)

    def increase_score(self):
        # On level up, changes the level in the screen
        self.level += 1
        self.update()

    def game_over(self):
        # Displays the game over message on the end of the game.
        self.goto(0, 0)
        self.write(f"Game Over! Your Level was: {self.level}", align="center", font=("Courier", 20, "bold"))