from turtle import Turtle

STARTING_POSITION = (0, -280)  # Player's initial position at the bottom of the screen
MOVE_DISTANCE = 10             # Pixels moved per key press
FINISH_LINE_Y = 280            # Y coordinate of the finish line (top of the screen)


class Player(Turtle):
   # Represents the player

    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
        self.setheading(90)          # Face upward
        self.goto(STARTING_POSITION)

    def move(self):
        #Move the player upwards to the finish line
        self.forward(MOVE_DISTANCE)

    def level_up(self):
        #resets the player position to start a new level
        self.goto(STARTING_POSITION)