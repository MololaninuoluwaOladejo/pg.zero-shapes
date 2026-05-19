import pgzrun
from random import randint
WIDTH = 300
HEIGHT = 300
TITLE="shapes"
def draw():
    r=225
    g=0
    b=randint(120,255)
    width = WIDTH
    height = HEIGHT - 200
    for i in range(23):

        rect = Rect((0,0),(width,height))
        rect.center = 150,150
        screen.draw.rect(rect,(r,g,b))

        r-=10
        g+=10
        width-=5
        height+=5



























pgzrun.go()