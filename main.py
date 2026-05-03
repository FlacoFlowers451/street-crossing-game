import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Screen setup
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)  # Disable auto-rendering for manual control
screen.listen()   # Enable keyboard input

# Initialize game objects
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()
scoreboard.update()

# Bind the "Up" arrow key to the player's move method
screen.onkey(player.move, "Up")

# Main game loop
game_is_on = True
while game_is_on:
    time.sleep(0.1)       # Control game speed
    screen.update()       # Manually refresh the screen each frame

    car_manager.create_car()  # Attempt to spawn a new car each frame
    car_manager.move_car()    # Move all active cars to the left

    # Check if player has reached the finish line
    if player.ycor() >= 280:
        player.level_up()
        car_manager.level_up()
        scoreboard.increase_score()

    # Check for collision between player and any car
    for car in car_manager.all_cars:
        if player.distance(car) < 20:
            scoreboard.game_over()
            game_is_on = False

# Keep the window open until the user clicks
screen.exitonclick()