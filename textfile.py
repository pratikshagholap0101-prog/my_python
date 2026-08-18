import turtle
import math
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("❤️ Heart Animation")
screen.tracer(0)

heart = turtle.Turtle()
heart.hideturtle()
heart.speed(0)
heart.color("red")

def draw_heart(scale):
    heart.clear()
    heart.penup()

    points = []
    for i in range(361):
        t = math.radians(i)
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        points.append((x * scale, y * scale))

    heart.goto(points[0])
    heart.pendown()
    heart.begin_fill()

    for x, y in points:
        heart.goto(x, y)

    heart.end_fill()
    screen.update()

scale = 12
direction = 1

while True:
    draw_heart(scale)

    scale += 0.25 * direction

    if scale >= 14:
        direction = -1
    elif scale <= 11:
        direction = 1

    time.sleep(0.03)

turtle.done()