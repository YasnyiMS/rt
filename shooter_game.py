
from pygame import *
from random import randint

font.init()
font1 = font.SysFont('Arial', 36)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))

font2 = font.SysFont('Arial', 36)


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

# нам нужны такие картинки:
img_back = "galaxy.jpg" 
img_bullet = "bullet.png"  
img_hero = "rocket.png"  
img_enemy = "ufo.png"  
img_asteroid = "asteroid.png"  

score = 0 
goal = 10  
lost = 0  
max_lost = 3  
health = 3  


class GameSprite(sprite.Sprite):
  
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
     
        sprite.Sprite.__init__(self)

   
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

    
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
  
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed


    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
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
        self.rect.y += self.speed
     
        if self.rect.y < 0:
            self.kill()


class Asteroid(GameSprite):
  
    def update(self):
        self.rect.y += self.speed
        # исчезает, если дойдет до края экрана
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0

win_width = 700
win_height = 500
display.set_caption("Shooter")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))


ship = Player(img_hero, 5, win_height - 100, 80, 100, 10)


monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster)


asteroids = sprite.Group()
for i in range(1, 4):
    asteroid = Asteroid(img_asteroid, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
    asteroids.add(asteroid)

bullets = sprite.Group()


finish = False


run = True  
while run:
    
    for e in event.get():
        if e.type == QUIT:
            run = False
        
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()


    if not finish:
        # обновляем фон
        window.blit(background, (0, 0))

        
        ship.update()
        monsters.update()
        bullets.update()
        asteroids.update()

        
        ship.reset()
        monsters.draw(window)
        bullets.draw(window)
        asteroids.draw(window)


        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
  
            score = score + 1
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)


        if sprite.spritecollide(ship, monsters, False) or sprite.spritecollide(ship, asteroids, False):
            health -= 1

            if health <= 0:
                finish = True
                window.blit(lose, (200, 200))
    

        if lost >= max_lost:
            finish = True
            window.blit(lose, (200, 200))

        
        if score >= goal:
            finish = True
            window.blit(win, (200, 200))


        text = font2.render("Счет: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))

        text_lose = font2.render("Пропущено: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))

        text_health = font2.render("Здоровье: " + str(health), 1, (255, 255, 255))
        window.blit(text_health, (10, 80))

        display.update()
   

    else:
        finish = False
        score = 0
        lost = 0
        health = 3


        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        for a in asteroids:
            a.kill()

        time.delay(3000)


        for i in range(1, 6):
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

  
        for i in range(1, 4):
            asteroid = Asteroid(img_asteroid, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
            asteroids.add(asteroid)

    time.delay(50)

    # #Создай собственный Шутер!
# #блок импортов
# from pygame import *
# from random import randint
# #создание классов
# class GameSprite(sprite.Sprite):
#     def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
#         super().__init__()
#         self.image = transform.scale(image.load(player_image), (size_x, size_y))
#         self.rect = self.image.get_rect()
#         self.rect.x = player_x
#         self.rect.y = player_y
#         self.size_x = size_x
#         self.size_y = size_y
#         self.speed = player_speed
#     def reset(self):
#         window.blit(self.image, (self.rect.x, self.rect.y))
        
# class Player(GameSprite):
#     def update(self):
#         keys = key.get_pressed()
#         if keys[K_LEFT] and self.rect.x > 5:
#             self.rect.x -= self.speed
#         if keys[K_RIGHT] and self.rect.x < win_width - 80:
#             self.rect.x += self.speed

#     def fire(self):
#         bullet = Bullet(bullet_picture, self.rect.centerx, self.rect.top, 15, 10, 7)
#         bullets.add(bullet)

# lost = 0
# class Enemy(GameSprite):
#     def update(self):
#         self.rect.y += self.speed
#         global lost
#         if self.rect.y > win_height:
#             self.rect.x=randint(80, win_width - 80)
#             self.rect.y = 0
#             lost = lost + 1

# class Bullet(GameSprite):
#     def update(self):
#         self.rect.y -= self.speed
#         if self.rect.y < 0:
#             self.kill()
# class Asteroid(GameSprite):
#     def update(self):
#         self.rect.y += self.speed
#         if self.rect.y > win_height:
#             self.rect.x=randint(80, win_width - 80)
#             self.rect.y = 0
# #создание переменых
# background_picture = 'galaxy.jpg'
# rocket_picture = 'rocket.png'
# ufo_picture = 'ufo.png'
# bullet_picture = 'bullet.png'
# asteroid_picture = 'asteroid.png'
# rocket_size_x = 80
# rocket_size_y = 100
# goal = 10
# max_lost = 3
# score = 0
# health = 3
# #создание окна приложения
# win_width = 700
# win_height = 500
# display.set_caption('Shooter Game')
# window = display.set_mode((win_width, win_height))
# background = transform.scale(image.load(background_picture), (win_width, win_height))

# font.init()
# font1 = font.SysFont('Arial', 36)
# win = font1.render('YOU WIN!', True, (255, 255, 255))
# lose = font1.render('YOU LOSE!', True, (180, 0, 0))

# font2 = font.SysFont('Arial', 36)

# #музыка
# mixer.init()
# mixer.music.load('space.ogg')
# #mixer.music.play()
# fire_sound = mixer.Sound('fire.ogg')


# #сoздание спрайтов
# player = Player(rocket_picture, 5, win_height - 100, rocket_size_x, rocket_size_y, 4)

# monsters = sprite.Group()
# for a in range(1, 6):
#     monster = Enemy(ufo_picture, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
#     monsters.add(monster)

# asteroids = sprite.Group()
# for a in range(1, 4):
#     asteroid = Asteroid(asteroid_picture, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
#     asteroids.add(asteroid)
# run = True
# finish = False
# FPS = 60
# clock = time.Clock()
# bullets = sprite.Group()

# while run:
#     for e in event.get():
#         if e.type == QUIT:
#             run = False
#         elif e.type == KEYDOWN:
#             if e.key == K_SPACE:
#                 player.fire()
#                 #fire_sound.play()
    
#     if not finish:
#         window.blit(background, (0,0))
#         player.update()
#         player.reset()
#         monsters.update()
#         monsters.draw(window)
#         bullets.draw(window)
#         text = font2.render("Счет: " + str(score), 1, (255, 255, 255))
#         text_lose = font2.render('Пропущено:' + str(lost), 1, (255,255,255))
#         window.blit(text_lose, (10, 50))
#         window.blit(text, (10, 20))
#         bullets.update()
#         asteroids.update()
#         collides_1 = sprite.groupcollide(monsters, bullets, True, True)
#         for i in collides_1:
#             score += 1
#             monster = Enemy(ufo_picture, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
#             monsters.add(monster)

#         collides_2 = sprite.spritecollide(player, asteroids, True, False)
#         for i in collides_2:
#             health -= 1
#             asteroid = Asteroid(asteroid_picture, randint(80, win_width - 80), -40, 80, 50, randint(1, 3))
#             asteroids.add(asteroid)

#         if lost >= max_lost or sprite.spritecollide(player, monsters, False) or health==0:
#             finish = True
#             window.blit(lose, (250, 200))
#         if score >= goal:
#             finish = True
#             window.blit(win, (250, 200))
#         display.update()
#         clock.tick(FPS)