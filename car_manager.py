from random import *
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5  # Initial speed of cars in pixels per frame
MOVE_INCREMENT = 10         # Speed increase applied on each level up
LANES = [-210, -140, -70, 0, 70, 140, 210]  # Y coordinates of each lane's center


class CarManager:
    #manages the creation, the movment and the velocity of the car objects

    def __init__(self):
        self.all_cars = []               # List of all active car Turtles
        self.speed = STARTING_MOVE_DISTANCE
        self.draw_lanes()                # Draw the road background on initialization

    def create_car(self):
       #Randomly tries to spawn a car into the lanes
        chance = randint(0, 3)
        lane_free = True

        if chance == 1:
            lane_choice = randint(0, 6)

            # Check if the chosen lane is occupied near the spawn point
            for car in self.all_cars:
                if car.xcor() > 150 and abs(car.ycor() - LANES[lane_choice]) < 1:
                    # car.ycor() may return floating point values (e.g. 149.9999999)
                    # so we use abs() to compare approximately instead of exact equality
                    lane_free = False

            if lane_free:
                new_car = Turtle()
                self.all_cars.append(new_car)
                new_car.shape("square")
                new_car.shapesize(stretch_wid=1, stretch_len=2)
                new_car.color(choice(COLORS))
                new_car.penup()
                new_car.setheading(180)  # Face left
                new_car.goto(280, LANES[lane_choice])

    def draw_lanes(self):
      #Draws the visual elements in the game
        painter = Turtle()
        painter.penup()
        painter.speed(0)

        # Green zone at the bottom (starting area)
        painter.color("green")
        painter.goto(-300, -300)
        painter.begin_fill()
        for _ in range(2):
            painter.forward(600)
            painter.left(90)
            painter.forward(90)
            painter.left(90)
        painter.end_fill()

        # Dark gray road surface
        painter.color("dark gray")
        painter.goto(-300, -210 - 35)
        painter.begin_fill()
        for _ in range(2):
            painter.forward(600)
            painter.left(90)
            painter.forward(490)
            painter.left(90)
        painter.end_fill()

        # Green zone at the top (finish area)
        painter.color("green")
        painter.goto(-300, 210 + 35)
        painter.begin_fill()
        for _ in range(2):
            painter.forward(600)
            painter.left(90)
            painter.forward(90)
            painter.left(90)
        painter.end_fill()

        # White border lines between lanes
        painter.color("white")
        painter.pensize(2)
        for i in range(7):
            painter.goto(-300, LANES[i] - 35)
            painter.pendown()
            painter.goto(300, LANES[i] - 35)
            painter.penup()
        painter.goto(-300, LANES[-1] + 35)
        painter.pendown()
        painter.goto(300, LANES[-1] + 35)
        painter.penup()

        # Gold dashed center lines for each lane
        painter.color("gold")
        painter.pensize(2)
        for i in range(7):
            y = LANES[i]
            x = -300
            while x < 300:
                painter.goto(x, y)
                painter.pendown()
                painter.goto(x + 20, y)
                painter.penup()
                x += 40

        painter.hideturtle()

    def move_car(self):
        #move all the cars to the left, and removes any that goes all the way to the left
        for car in self.all_cars[:]:  # Iterate over a copy to safely remove items
            car.forward(self.speed)
            if car.xcor() < -300:
                car.hideturtle()
                self.all_cars.remove(car)

    def level_up(self):
        #increses the difficulty of the game
        self.speed += MOVE_INCREMENT