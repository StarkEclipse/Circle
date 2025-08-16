import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 600
TITLE = "Circle"

def draw():
    r = 255
    g = 0
    b = randint(0, 255)

    screen.fill("white")

    center = (WIDTH // 2, HEIGHT // 2)
    r = 20

    for i in range(29):
        radius = r + i * 10
        color = (max(0, r - 10 * i), min(255, g + 10 * i), b)
        screen.draw.circle(center, radius, color)

def update():
    pass

pgzrun.go(