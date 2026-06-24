from pygame import *
from random import randint




win_height = 710
win_width = 1400
lost = 0
window = display.set_mode((win_width,win_height),RESIZABLE)
display.set_caption("Shooter")
background = transform.scale(image.load("galaxy.jpg"),(win_width,win_height))

mixer.init()
mixer.music.load('space.ogg')
fire_sound = mixer.Sound('fire.ogg')
lost_sound = mixer.Sound('Lost.mp3')
mines_health = mixer.Sound('Mines_health.mp3')
mixer.music.set_volume(10)
mixer.music.play()



class GameSprite(sprite.Sprite):
    def __init__(self, packman_image, packman_x, packman_y,size_x, size_y, packman_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(packman_image),(size_x,size_y))
        self.speed = packman_speed
        self.rect = self.image.get_rect()
        self.rect.x = packman_x
        self.rect.y = packman_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, packman_image, packman_x, packman_y,size_x, size_y, packman_speed):
        super().__init__(packman_image, packman_x, packman_y,size_x, size_y, packman_speed)
        self.image_right = transform.scale(image.load(packman_image),(65, 65))
        self.image_left = transform.flip(self.image_right,True,False)
        self.image = self.image_right
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
            self.image = self.image_left
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
            self.image = self.image_right
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_width - 80:
            self.rect.y += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.x + 25, self.rect.top, 15, 20, 15)
        bullets.add(bullet)
        
    
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost

        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()



monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy('asteroid.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 4))
    monsters.add(monster)

bullets = sprite.Group()

Rocket = Player('rocket.png', 500, win_height - 100, 100, 120, 10)









font.init()
font = font.Font(None, 70)
win = font.render('YOU WIN', True, (255, 215, 0))
lose = font.render('YOU LOSE', True, (180, 0, 0))








score = 0
goal = 25
max_lost = 75
Health = 5
maximum = 0






run = True
clock = time.Clock()
FPS = 90
finish = False


while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                Rocket.fire()
    if finish != True:

        window.blit(background,(0,0))

        Rocket.reset()

        Rocket.update()
        monsters.update()
        bullets.update()
        
        text = font.render("Score: " + str(score), 1,(255,255,255))
        window.blit(text, (10, 20))

        text = font.render("Missed: " + str(lost), 1,(255,255,255))
        window.blit(text, (10, 80))

        monsters.draw(window)
        bullets.draw(window )
    
        collides = sprite.groupcollide(monsters, bullets, True, True)

        for c in collides:
            score = score + 1
            monster = Enemy('asteroid.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 7))
            monsters.add(monster)
        if score >= goal:
            finish = True
            window.blit(win,(550, 300))
        if Health <= maximum or lost >= max_lost:
            finish = True
            mixer.music.stop()
            lost_sound.play()
            window.blit(lose, (550, 300))
        if sprite.spritecollide(Rocket, monsters, False):
            Health -= 1
            mines_health.play()
    else:
        finish = False
        score = 0
        lost = 0
        Health = 5
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        time.delay(3000)
        for i in range(1, 6):
            monster = Enemy('asteroid.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 4))
            monsters.add(monster)

    display.update()

    clock.tick(FPS)
    


