import turtle
import time
import random

screen = turtle.Screen()
screen.title("Python Turtle Traffic Simulation")
screen.setup(900, 600)
screen.bgcolor("white")
screen.tracer(0)


# Draw road
road = turtle.Turtle()
road.speed(0)
road.penup()
road.goto(-450, 100)
road.pendown()
road.color("black")
road.pensize(100)
road.forward(900)


# Road lines
line = turtle.Turtle()
line.speed(0)
line.color("yellow")
line.penup()
line.goto(-450,100)
line.pensize(3)

for i in range(15):
    line.pendown()
    line.forward(40)
    line.penup()
    line.forward(30)


# Traffic light
light = turtle.Turtle()
light.shape("circle")
light.shapesize(2)
light.penup()
light.goto(350,250)

signal = "RED"
light.color("red")


# Car class
class Car:

    def __init__(self,color,y):

        self.car = turtle.Turtle()
        self.car.shape("square")
        self.car.color(color)
        self.car.shapesize(1,2)
        self.car.penup()

        self.car.goto(random.randint(-400,-100),y)


    def move(self):

        if signal == "GREEN":
            self.car.forward(2)



cars = [
    Car("red",130),
    Car("blue",100),
    Car("green",70)
]



# Change traffic light
def change_light():

    global signal

    if signal == "RED":

        signal = "GREEN"
        light.color("green")

    else:

        signal = "RED"
        light.color("red")



screen.listen()
screen.onkey(change_light,"space")



# Main loop
while True:

    for car in cars:

        car.move()

        if car.car.xcor() > 450:
            car.car.goto(-450,car.car.ycor())


    screen.update()
    time.sleep(0.02)