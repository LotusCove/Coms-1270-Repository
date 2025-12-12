# Clara J             9/19/25             Lab C

# Making a thing with the Turtle module that makes a tridecahedron according to the size and place that is input

import turtle

def tridecagonTurtle(s, x, y, t):
    t = turtle.teleport(x, y)
    for i in range(13):
        t = turtle.forward(s)
        t = turtle.right(27.6923076923)


def main():
    screen = turtle.Screen

    t = turtle.Turtle

    screen = turtle.exitonclick
    s = int(input("What is each sides length: "))
    x = int(input("What is the x coordinate for the vertex: "))
    y = int(input("What is the y coordinate for the vertex: "))

    tridecagonTurtle(s,x,y,t)
if __name__ == "__main__":
    main()