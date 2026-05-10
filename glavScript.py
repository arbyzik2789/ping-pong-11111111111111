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
    def reset (self):
        window.blit(self.image,(self.rect.x,self.rect.y))

FPS = 60
clock = time.Clock()
game =  True
plr1 = SpriteClass('plr1.bmp',100,30,15,75,5)
plr2 = SpriteClass('plr2.bmp',700,30,15,75,5)
ball = SpriteClass('ball.bmp',372.5,randint(1,450),55,55,1)
balldvish = {randint(-3,3),0}
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    keys_pressed = key.get_pressed()
    if keys_pressed[K_w]:
        if plr1.rect.y > 0:
            plr1.rect.y -= plr1.speed
    elif keys_pressed[K_s]:
        if plr1.rect.y < 500-plr1.w:
            plr1.rect.y += plr1.speed
    keys_pressed = key.get_pressed()
    if keys_pressed[K_UP]:
        if plr2.rect.y > 0:
            plr2.rect.y -= plr2.speed
    elif keys_pressed[K_DOWN]:
        if plr2.rect.y < 500-plr2.w:
            plr2.rect.y += plr2.speed

    #draw========================================================================== 
    window.fill(back)

    plr1.reset()
    plr2.reset()
    ball.reset()
    display.update()
    clock.tick(FPS)


