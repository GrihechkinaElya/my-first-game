import pygame
from .character import Character
from ..map import map1
from ..image import Sprite
from ..settings import screen
from .hero import main_hero

class FlyEnemy(Character):
    def __init__(self, x, y, width, height, finish_x, speed):
        Character.__init__(self, x, y, width, height, "enemy1/fly/0.png", speed)
        self.list_fly = self.create_animation_list("enemy1/fly",2)  
        self.list_fly_left = self.create_animation_list("enemy1/fly",2,True)
        self.finish_x = finish_x
        self.start_x = x
        self.barrel = Sprite(0,0,50,50,"enemy1/barrel/0.png")
        self.barrel.list_explosion = self.barrel.create_animation_list("enemy1/barrel",8)
        self.barrel_counter = 0
        self.barrel_explosion = False
        self.list_death = self.create_animation_list("enemy1/death" ,5)
        self.list_death_left = self.create_animation_list("enemy1/death" ,5 , True)
        
    def atack(self):
        rect = pygame.Rect(self.x + self.width / 2 - 1,self.y +self.height * 0.75 ,2,700)
        # pygame.draw.rect(screen,"red",rect)
        if main_hero.hero_rect.colliderect(rect) and self.barrel_counter == 0:
            self.barrel.x = self.x + 45
            self.barrel.y = self.y + self.height * 0.75
            self.barrel_counter = 150
        self.move_barrel()
        
    def move_barrel(self):
        if self.barrel_counter > 0:
            self.barrel_counter -= 1
            self.barrel.y += 4
            self.barrel.show_image()
            self.barrel_rect = pygame.Rect(self.barrel.x , self.barrel.y , self.barrel.width , self.barrel.height)
            if self.barrel_rect.colliderect(main_hero.hero_rect):
                if main_hero.has_protect == True:
                    main_hero.has_protect = False
                else:
                    main_hero.count_hearts -= 1
                self.barrel_explosion = True
                self.barrel_counter = -40
            for block in map1.collision_list:
                block_rect = pygame.Rect(block.x,block.y, block.width, block.height)
                if self.barrel_rect.colliderect(block_rect):
                    self.barrel_explosion = True
                    self.barrel_counter = -40
                    break 
        if self.barrel_counter < 0:
            self.barrel_counter += 1
        if self.barrel_explosion:
            self.barrel.show_image()
            if self.barrel.image_counter == 38:
                self.barrel_explosion = False
            self.barrel.play_animation(5 , 39 , self.barrel.list_explosion)
                
                
                
    def animation(self):
        if self.death == False:
            self.fly()
            self.atack()
        else:
            self.play_animation(10 , 50 , self.list_death , self.list_death_left )
            self.y += 4
            if self.y >= 700:
                map1.enemy_list.remove(self)
            
            
            
            

    def fly(self):
        if self.direction == 'right':
            self.x += self.speed
            if self.x >= self.finish_x:
                self.direction = 'left'
        else:
            self.x -= self.speed
            if self.x <= self.start_x:
                self.direction = 'right'
                
        self.play_animation(15,29, self.list_fly, self.list_fly_left)
        
        
fly_enemy1 = FlyEnemy(100, 50, 140, 140, 1300, 3)
map1.enemy_list.append(fly_enemy1)

