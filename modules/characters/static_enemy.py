from .character import *
from ..map import map1
from .hero import main_hero
class StaticEnemy(Character):
    def __init__ (self , x , y, width, height, direction):
        Character.__init__(self , x, y, width, height, "enemy2/atack/0.png", 0)
        self.direction = direction
        self.list_atack = self.create_animation_list('enemy2/atack', 6)
        self.list_atack_left = self.create_animation_list('enemy2/atack', 6,True)
        self.list_death = self.create_animation_list("enemy2/death", 6 )
        self.list_death_left = self.create_animation_list("enemy2/death", 6,True)
        
        
            
    def animation(self):
        if self.death == False:
        
            if self.image_counter > 0 :
                self.play_animation(10, 59, self.list_atack, self.list_atack_left)
            else:
                if self.direction == "right" :
                    
                    self.image  = self.list_atack[0]
                else:
                    self.image = self.list_atack_left[0]
            self.attack()
        else:
            self.play_animation(10,60,self.list_death ,self.list_death_left)
            if self.image_counter == 59:
                map1.enemy_list.remove(self)
            
            
    def attack(self):
        
        if self.direction == 'right':
            enemy_rect = pygame.Rect(self.x + self.width/2, self.y, self.width * 0.75, self.height)
        else:
            enemy_rect = pygame.Rect(self.x - self.width/4, self.y, self.width * 0.75, self.height)
        # pygame.draw.rect(screen,'yellow',enemy_rect
        
        if main_hero.hero_rect.colliderect(enemy_rect) and self.image_counter == 0:
            self.image_counter = 1

        if self.image_counter == 58 and main_hero.hero_rect.colliderect(enemy_rect):
            if main_hero.has_protect == True:
                main_hero.has_protect = False
            else:
                main_hero.count_hearts -= 1
            
enemy2 = StaticEnemy(730 ,370, 80, 80, 'right')
enemy3 = StaticEnemy(600,570,80,80, "left")
map1.enemy_list.append(enemy2)
map1.enemy_list.append(enemy3)










