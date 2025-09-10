from pygame import *

from random import randint

font.init()



class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (45, 45))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y


    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        
        old_x, old_y = self.rect.x, self.rect.y

        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

        for wall in walls:
            if sprite.collide_rect(self, wall):
                self.rect.x, self.rect.y = old_x, old_y
                break




class Wall(sprite.Sprite):
    def __init__(self,  wall_x, wall_y,wall_w_h, new_color = (0,200,40)):
        super().__init__()
        self.image = Surface(wall_w_h)
        self.image.fill(new_color)
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


WIN_COLOR = (10, 255, 255)

font_impact = font.SysFont("impact", 70, )


win_text = font_impact.render("YOU WON!", True, WIN_COLOR)



win_width = 700
win_height = 500



def draw_text(text):
    window.blit(text, (win_width/2, win_height/2))


window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load(
    "background.jpg"), (win_width, win_height))


player = Player('hero.png', 5, win_height - 80, 4)

final = GameSprite('treasure.png', 350, 250, 0)

walls = [
    Wall(100, 100, (200, 10))
]





game = True
finish = False
clock = time.Clock()
FPS = 60



mixer.init()
mixer.music.load('jungles.ogg')
#mixer.music.play()


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    
    if finish != True:
        window.blit(background, (0, 0))
        player.update()


        player.reset()
        final.reset()
        
        
            
        for wall in walls:
            wall.draw_wall()

    
    
    display.update()
    clock.tick(FPS)