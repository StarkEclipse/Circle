import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 600
TITLE = "Shapes"

def draw():

    screen.fill("white")

    # screen.draw.line((20,20),(200,200),(0,0,255))
    screen.draw.circle((150,150),40, (255,255,0))

def update():
    pass

pgzrun.go()