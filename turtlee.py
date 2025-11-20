import turtle
import random

turtle.speed(0)
turtle.bgcolor('black')
turtle.tracer(0)
turtle.colormode(255)

class Polygon:
    def __init__(self, sides):
        self.sides = sides
        self.size = random.randint(50, 150)
        self.angle = random.randint(0, 90)
        self.pos_x = random.randint(-300, 300)
        self.pos_y = random.randint(-200, 200)
        self.color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        self.border = random.randint(1, 10)

    def draw(self):
        turtle.penup()
        turtle.goto(self.pos_x, self.pos_y)
        turtle.setheading(self.angle)
        turtle.color(self.color)
        turtle.pensize(self.border)
        turtle.pendown()
        for _ in range(self.sides):
            turtle.forward(self.size)
            turtle.left(360 / self.sides)
        turtle.penup()

    def shrink(self):
        ratio = 0.618
        turtle.penup()
        turtle.goto(self.pos_x, self.pos_y)
        turtle.setheading(self.angle)
        turtle.forward(self.size*(1-ratio)/2)
        turtle.left(90)
        turtle.forward(self.size*(1-ratio)/2)
        turtle.right(90)
        pos = turtle.pos()
        self.pos_x = pos[0]
        self.pos_y = pos[1]
        self.size = self.size * ratio

class Triangle(Polygon):
    def __init__(self):
        super().__init__(3)

class Square(Polygon):
    def __init__(self):
        super().__init__(4)

class Pentagon(Polygon):
    def __init__(self):
        super().__init__(5)

class Drawing:
    def __init__(self):
        self.choice = int(input("Choose art number (1–9): "))

    def draw_choice(self):
        for i in range(30):
            if self.choice == 1:
                shape = Triangle()
                shape.draw()
            elif self.choice == 2:
                shape = Square()
                shape.draw()
            elif self.choice == 3:
                shape = Pentagon()
                shape.draw()
            elif self.choice == 4:
                if i % 2 == 0:
                    shape = Pentagon()
                elif i % 3 == 0:
                    shape = Square()
                else:
                    shape = Triangle()
                shape.draw()
            elif self.choice == 5:
                shape = Triangle()
                for _ in range(3):
                    shape.draw()
                    shape.shrink()
            elif self.choice == 6:
                shape = Square()
                for _ in range(3):
                    shape.draw()
                    shape.shrink()
            elif self.choice == 7:
                shape = Pentagon()
                for _ in range(3):
                    shape.draw()
                    shape.shrink()
            elif self.choice == 8:
                if i % 2 == 0:
                    shape = Pentagon()
                elif i % 3 == 0:
                    shape = Square()
                else:
                    shape = Triangle()
                shape.draw()
                shape.shrink()
                shape.draw()
            elif self.choice == 9:
                shape = random.choice([Triangle, Square, Pentagon])()
                shape.draw()
                if random.random() < 0.5:
                    shape.shrink()
                    shape.draw()
        turtle.update()
        turtle.done()

Drawing().draw_choice()
