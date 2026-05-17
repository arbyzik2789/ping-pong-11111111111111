from pygame import *
from random import *
back = (79,198,242)
window = display.set_mode((800,500))
display.set_caption('ping pong')
window.fill(back)
#background = transform.scale(image.load('background.png'),(800,500))
font.init()
font = font.SysFont('Arial', 30)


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
from time import *
game =  True
plr1 = SpriteClass('plr1.bmp',100,30,15,75,5)
plr2 = SpriteClass('plr2.bmp',700,30,15,75,5)
ball = SpriteClass('ball.bmp',372.5,randint(1,450),55,55,1)

score1 = 0
score2 = 0 

balldvish = [-2,0]
while game:
    plr1.speed += 0.00035
    plr2.speed += 0.00035
    if balldvish[0] > 0:
        balldvishXNew = balldvish[0]+0.00035
    else:
        balldvishXNew = balldvish[0]-0.00035
    balldvish = balldvishXNew,balldvish[1]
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
    
    #ball 
    ball.rect.x += balldvish[0]
    ball.rect.y += balldvish[1]
    #plrTouch
    if ball.rect.colliderect(plr1):
        balldvish = balldvish[0]*-1,randint(-3000,3000)*0.001
        print(balldvish)
    elif ball.rect.colliderect(plr2):
        balldvish = balldvish[0]*-1,randint(-3000,3000)*0.001
    #stenaTouch
    if ball.rect.y < 0:
        balldvish = balldvish[0],randint(1,3000)*0.001
    elif ball.rect.y > 500-ball.w:
        balldvish = balldvish[0],randint(-3000,-1)*0.001
    #loseSistem
    if ball.rect.x > 750:
        score1 += 1
        ball.rect.x,ball.rect.y = 372.5,randint(1,450)
        plr1.speed = 5
        plr2.speed = 5
        balldvish = balldvish = [-2,0]
    elif ball.rect.x < 0:
        score2 += 1
        ball.rect.x,ball.rect.y = 372.5,randint(1,450)
        plr1.speed = 5
        plr2.speed = 5
        balldvish = balldvish = [-2,0]

    #draw========================================================================== 
    window.fill(back)
    plr1.reset()
    plr2.reset()
    txt1 = font.render('Score:'+str(score1),True,(255,255,255))
    txt2 = font.render('Score:'+str(score2),True,(255,255,255))
    window.blit(txt1,(0,50))
    window.blit(txt2,(680,50))
    ball.reset()
    display.update()
    clock.tick(FPS)


