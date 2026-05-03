from pygame import *
from random import *
back = (79,198,242)
window = display.set_mode((800,500))
display.set_caption('ping pong')
window.fill(back)
#background = transform.scale(image.load('background.png'),(800,500))
font.init()
font1 = font.SysFont('Arial', 15)


class SpriteClass(sprite.Sprite):
    def __init__(self,p_image,x,y,h,w,speed):
        super().__init__()
        self.image = transform.scale(image.load(p_image),(h,w))
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x
        self.rect.y = y
        self.h = h
        self.w = w 
        self.speed = speed
    

FPS = 60
clock = time.Clock()
game =  True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    keys_pressed = key.get_pressed()
    if keys_pressed[K_r]:
            print('a')
            



    display.update()
    clock.tick(FPS)



