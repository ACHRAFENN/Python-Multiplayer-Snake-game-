import turtle
import random
import time
from apple import Apple
from snake import Snake


def displayinstructions():
    print(
        """
            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                            Snake Game
            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

                            instructions:
                    >(Player one) use the arrow keys on 
                your keyboard to control the purple snake.
                    >(Player two) use the AWSD keys on 
                your keyboard to control the blue snake.
                    >do not let your snake reach the
                edges of the screen.
                    >direct your snake to reach the red
                apple.
                    >do not let your snake eat its own 
                tail.
                    >the first player to get to the apple
                gets the score augmentation.
                    >if the snakes collide head to head
                or one bites the tail of the other, the
                game is over.
                    >double click on the screen to get
                started.
            
        """
    )


def drawborders():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(5)
    pen.color("#FFFFFF")
    pen.pensize(2)
    pen.penup()
    pen.setpos(-199, -199)
    pen.pendown()
    for i in range(4):
        pen.fd(398)
        pen.left(90)


screen = turtle.Screen()
screen.tracer(0, 0)
screen.setup(400, 400)  # 400 by 400 pixels
screen.bgcolor("Silver")

drawborders()

apple = Apple("#FF0000", random.randint(0, 19), random.randint(0, 19))
apple.draw()

snake1 = Snake("#FF00FF", "#800080", "right", 0, 19)
snake1.draw()

snake2 = Snake("#0000FF", "#191970", "left", 19, 0)
snake2.draw()


# the startGame function has the two arguments x, y because later the onScreenClick method invokes it with the coordinates clicked on the canvas
def startGame(x, y):
    screen.onscreenclick(None)
    global gameOver
    if gameOver:
        # this condition is only true if the game is starting over
        apple.respawn([], [])
        snake1.restart(0, 19, "right")
        snake2.restart(19, 0, "left")
        gameOver = False
        print("starting game")
    while not gameOver:
        screen.bgcolor("Silver")
        gameOver = snake1.move() or snake2.move()
        if gameOver:
            break  # here I check if the game is over because of the isBitingTail() condition inside the move() methods

        elif snake1.isOffScreen():
            print("player one is out of the edges")
            gameOver = True
        elif snake2.isOffScreen():
            print("player two is out of the edges")
            gameOver = True
        elif (
            snake1.position[0] == snake2.position[0]
            and snake1.position[1] == snake2.position[1]
        ):
            print("snake headbutt!!")
            gameOver = True
        elif tuple(snake1.position) in snake2.tail:
            print("snake1 ate snake2!")
            gameOver = True
        elif tuple(snake2.position) in snake1.tail:
            print("snake2 ate snake1!")
            gameOver = True

        elif (
            snake1.position[0] == apple.position[0]
            and snake1.position[1] == apple.position[1]
        ):
            snake1.score += 1
            print(
                f"Player one Score:{snake1.score} points, Player two score:{snake2.score} points. "
            )
            snake1.grow()
            apple.respawn(snake1.tail, snake2.tail)
        elif (
            snake2.position[0] == apple.position[0]
            and snake2.position[1] == apple.position[1]
        ):
            snake2.score += 1
            print(
                f"Player one Score:{snake1.score} points, Player two score:{snake2.score} points. "
            )
            snake2.grow()
            apple.respawn(snake1.tail, snake2.tail)

        screen.update()
        time.sleep(0.25)

    screen.onscreenclick(startGame, 1)


displayinstructions()

# here I used the lambda function because the method onkey requires an "argumentless" function to be passed
screen.listen()
screen.onkey(lambda: snake1.changedirection("up"), "Up")
screen.onkey(lambda: snake1.changedirection("down"), "Down")
screen.onkey(lambda: snake1.changedirection("right"), "Right")
screen.onkey(lambda: snake1.changedirection("left"), "Left")
screen.onkey(lambda: snake2.changedirection("up"), "w")
screen.onkey(lambda: snake2.changedirection("down"), "s")
screen.onkey(lambda: snake2.changedirection("right"), "d")
screen.onkey(lambda: snake2.changedirection("left"), "a")


screen.onscreenclick(startGame, 1)

gameOver = False


screen.mainloop()
