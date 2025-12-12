# Clara Jacobs             9/17/2025             Lab C

# Using the turtle module to make my initial CJ

import turtle

screen = turtle.Screen()
steve = turtle.Turtle()

screen.bgcolor("pink")
steve.pencolor("black")
steve.pensize(10)

for i in range(2):

    steve.teleport(-100,-75)
    steve.right(135)
    steve.forward(100)
    steve.right(90)
    steve.forward(100)
    steve.right(45)
    steve.forward(150)
    steve.right(45)
    steve.forward(100)
    steve.right(90)
    steve.forward(100)
    steve.left(45)

    steve.teleport(200,-75)

    steve.right(135)
    steve.forward(100)
    steve.right(90)
    steve.forward(100)
    steve.right(45)
    steve.teleport(200,-75)
    steve.forward(200)
    steve.right(90)
    steve.forward(100)
    steve.right(180)
    steve.forward(200)
    steve.right(180)

    steve.pencolor("orange")
    steve.pensize(3)

screen.exitonclick()