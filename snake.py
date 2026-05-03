import turtle


class Snake(turtle.Turtle):
    def __init__(self, headcolor, tailcolor, direction, xpos, ypos):
        super().__init__()
        self.headColor = headcolor
        self.tailColor = tailcolor
        self.position = [xpos, ypos]
        self.score = 0
        self.direction = direction
        self.tail = []

    def draw(self):
        # drawing the head first
        self.clear()
        self.shape("square")
        self.color(self.headColor)
        self.penup()
        self.hideturtle()
        self.setpos(-190 + self.position[0] * 20, 190 - self.position[1] * 20)
        self.stamp()

        # drawing the tail
        for i in self.tail:
            self.color(self.tailColor)
            self.setpos(-190 + i[0] * 20, 190 - i[1] * 20)
            self.stamp()
        if len(self.tail) >= 1:
            self.tail.append((self.position[0], self.position[1]))
            self.tail.pop(0)

    def move(self):
        if self.direction == "right":
            self.position[0] += 1
        elif self.direction == "left":
            self.position[0] -= 1
        elif self.direction == "up":
            self.position[1] -= 1
        elif self.direction == "down":
            self.position[1] += 1
        if self.isBitingTail():
            print("game over")
            return True
        self.draw()
        return False

    def grow(self):
        self.tail.append((self.position[0], self.position[1]))

    def isOffScreen(self):
        if (
            self.position[0] > 19
            or self.position[0] < 0
            or self.position[1] > 19
            or self.position[1] < 0
        ):
            return True
        else:
            return False

    def isBitingTail(self):
        for i in self.tail:
            if i[0] == self.position[0] and i[1] == self.position[1]:
                return True

        return False

    OPPOSITES = {"up": "down", "left": "right", "down": "up", "right": "left"}

    def changedirection(self, direction):
        if not direction == Snake.OPPOSITES.get(self.direction):
            self.direction = direction  # I put this opposites condition check here because of the 180 degrees turn suicide move

    def restart(self, xpos, ypos, direction):
        self.position[0] = xpos
        self.position[1] = ypos
        self.direction = direction
        self.tail = []
        self.score = 0
        self.draw()
