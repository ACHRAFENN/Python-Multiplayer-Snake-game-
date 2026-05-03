import turtle
import random


class Apple(turtle.Turtle):
    def __init__(self, color, x, y):
        super().__init__()
        self.appleColor = color
        self.shape("circle")
        self.position = [x, y]

    def draw(self):
        self.clear()
        self.color(self.appleColor)
        self.penup()
        self.hideturtle()
        self.setpos(-190 + self.position[0] * 20, 190 - self.position[1] * 20)
        self.stamp()

    def respawn(self, tail1, tail2):
        # here added this while loop so that the apple never spawns on a snakes tail as the snake grow bigger
        while tuple(self.position) in tail1 or tuple(self.position) in tail2:
            self.position = [random.randint(0, 19), random.randint(0, 19)]

        self.draw()
