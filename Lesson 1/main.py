import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 600
TITLE = "Shapes"

def draw():
    r = 255
    g = 0
    b = randint(0,255)

    width = WIDTH 
    height = HEIGHT - 100

    screen.fill("white")
    
    for _ in range(20):
        rect = Rect((0,0),(width, height))
        rect.center = 300,300
        screen.draw.rect(rect, (r,g,b))
        width -= 10
        height += 10
        r -= 10
        g += 10

def update():
    pass

pgzrun.go()