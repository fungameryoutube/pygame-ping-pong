from pygame import *
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, x, y, speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (player_x, player_y))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update1(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 350:
            self.rect.y += self.speed
    def update2(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 350:
            self.rect.y += self.speed

class Ball(GameSprite):
    def update(self):
        global speed_y
        global speed_x
        self.rect.x += speed_x
        self.rect.y += speed_y
        if ball.rect.y > 450 or ball.rect.y < 0:
            speed_y *= -1

window = display.set_mode((700, 500))
display.set_caption('PingPong')
font.init()
font1 = font.Font(None, 35)
lose_text1 = font1.render('Проиграл игрок N1!', True, (180, 0 , 0))
font2 = font.Font(None, 35)
lose_text2 = font1.render('Проиграл игрок N2!', True, (180, 0 , 0))

ball = Ball('pixil-frame-0.png', 75, 75, 350, 250, 3)
player1 = Player('pixil-frame-0 (1).png', 25, 175, 0, 175, 10)
player2 = Player('pixil-frame-0 (2).png', 25, 175, 675, 175, 10)
clock = time.Clock()
FPS = 60
speed_x = 3
speed_y = 3
game = True
finish = False
while game:
    

    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.fill((255,255,255))
        ball.reset()
        player1.update1()
        player1.reset()
        player2.update2()
        player2.reset()
        ball.update()
        
    if sprite.collide_rect(player1, ball) or sprite.collide_rect(player2, ball):
        speed_x *= -1

    if ball.rect.x < 0:
        finish = True
        window.blit(lose_text1, (200, 200))
    if ball.rect.x > 700:
        finish = True
        window.blit(lose_text2, (200, 200))    
    display.update()
    clock.tick(FPS)
