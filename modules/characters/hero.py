from .character import Character
import pygame
from ..image import Sprite
from ..settings import screen
from ..map import map1 
class Hero(Character):
    def __init__(self, x, y, width, height, name, speed , hearts = 3):
        Character.__init__(self, x, y, width, height, name, speed)
        self.list_run = self.create_animation_list("hero/run", 6)
        self.list_run_left = self.create_animation_list("hero/run", 6, True )
        self.list_jump = self.create_animation_list("hero/jump", 2)
        self.list_jump_left = self.create_animation_list("hero/jump", 2, True)
        self.list_breath = self.create_animation_list("hero/breath", 11)
        self.list_crawl = self.create_animation_list("hero/crawl", 5)
        self.list_crawl_left = self.create_animation_list('hero/crawl', 5, True)
        self.count_hearts = hearts
        self.max_hearts = hearts
        self.image_heart = Sprite(0,25,50,50,"heart.png")
        self.image_empty_heart = Sprite(0,25,50,50,"empty_heart.png")
        self.shoot_counter = 0
        self.bullet = Sprite(0,0,20,20,"hero/bullet.png")
        self.battery_count = 5
        self.battery = Sprite(25, 30, 40, 40, 'hero/battery/5.png')
        self.battery.list_animation = self.battery.create_animation_list('hero/battery', 6)
        self.on_ladder = False
        self.list_climb = self.create_animation_list('hero/climb', 2)
        self.has_key = False
        self.has_protect = False
        self.image_protect = Sprite(25,80,40,40,"protect.png")
        
        
    
        # Властивість яка відповідає за те чи тримає 
        # персонаж бластер
        # False - не тримає, True - тримає
        self.is_hold_blaster = False
    
        # Створюємо анімації для бігу з бластером
        self.list_shooting_run = self.create_animation_list('hero/shooting_run', 6)
        self.list_shooting_run_left = self.create_animation_list('hero/shooting_run', 6, True)
        
    def jump(self):
        if self.list_key[pygame.K_SPACE] and self.can_fall == False and self.can_crawl == False:
        
    
            # Задаємо кількість кадрів для прижку
            self.jump_counter = 23

        # Створюємо умову яка відповідає за підрахунок прижк
        if self.jump_counter > 0:
            self.jump_counter -= 1
            self.y -= 9
            if self.direction == "left":
                self.image = self.list_jump_left[0]
            else:
                self.image = self.list_jump[0]

    def move(self):
        self.list_key = pygame.key.get_pressed()
        self.check_collision()
        self.jump()
        self.attack()
        self.climb()
        
        if self.list_key[pygame.K_LSHIFT]:
            self.can_crawl = True
        elif self.can_stand_up:
            self.can_crawl = False
            
        
        
        
        if self.list_key[pygame.K_RIGHT] and self.can_move_right:
            
            self.direction = "right"
            if self.can_crawl:
                self.x += self.speed / 3
                self.play_animation(15, 74, self.list_crawl, self.list_crawl_left)
            else:
                self.x += self.speed
                
                if self.is_hold_blaster:
                    self.play_animation(5, 29, self.list_shooting_run, self.list_shooting_run_left)
                else:
                    self.play_animation(5, 29, self.list_run, self.list_run_left)

        elif self.list_key[pygame.K_LEFT] and self.can_move_left:
            self.direction = "left"
            if self.can_crawl:
                self.x -= self.speed / 3
                self.play_animation(15, 74, self.list_crawl, self.list_crawl_left)
            else:
                self.x -= self.speed
            # Створюємо умову яка перевіряє чи тримає персонаж бластер
            # Якщо тримає, то запускаємо анімацію бігу з бластером,
            # якщо ні - то звичайний біг
                if self.is_hold_blaster:
                    self.play_animation(5, 29, self.list_shooting_run, self.list_shooting_run_left)
                else:
                    self.play_animation(5, 29, self.list_run, self.list_run_left)
                    
        elif self.jump_counter == 0 and self.can_fall == False:
            if self.can_crawl:
                if self.direction == "left":
                    self.image = self.list_crawl_left[0]
                else:
                    self.image = self.list_crawl[0]
            else:
                self.play_animation(15, 164, self.list_breath)
            
        if self.can_fall and self.on_ladder == False:
            self.y += 4
            if self.direction == "left":
                self.image = self.list_jump_left[1]
            else:
                self.image = self.list_jump[1]
                
    def show_stats(self):
        for count in range(self.max_hearts):
            if count < self.count_hearts:
                screen.blit(self.image_heart.image,(50*(count+2),25))
            else:
                screen.blit(self.image_empty_heart.image,(50*(count+2),25))
        self.battery.show_image()
        if self.has_protect == True:
            self.image_protect.show_image()
        
                
                
    def attack(self):
        if self.list_key[pygame.K_e] and self.is_hold_blaster and self.shoot_counter == 0 and self.battery_count > 0:
            self.battery_count -= 1
            self.battery.image = self.battery.list_animation[self.battery_count]
            self.shoot_counter = 200
            self.bullet.x = self.x + self.width /2
            self.bullet.y = self.y + self.height /2
            self.bullet.direction = self.direction
            if self.bullet.direction == "right":
                self.bullet.image = self.bullet.load_image("hero/bullet.png",False)
            else:
                self.bullet.image = self.bullet.load_image("hero/bullet.png",True)
        if self.shoot_counter > 0:
            self.move_bullet()
        if self.shoot_counter < 0:
            self.shoot_counter += 1
    def move_bullet(self):
        if self.bullet.direction == "right":
            self.bullet.x += 8
        else:
            self.bullet.x -= 8
        self.bullet.show_image()
        self.shoot_counter -= 1
        self.bullet_rect = pygame.Rect(self.bullet.x, self.bullet.y, self.bullet.width, self.bullet.height)
        for enemy in map1.enemy_list:
            enemy_rect = pygame.Rect(enemy.x, enemy.y, enemy.width, enemy.height)
            if self.bullet_rect.colliderect(enemy_rect):
                enemy.death = True
                enemy.image_counter = 0 
                
                
                self.shoot_counter = -50
        for block in map1.collision_list:
            block_rect = pygame.Rect(block.x, block.y, block.width, block.height)
            if self.bullet_rect.colliderect(block_rect):
                self.shoot_counter = -50
                break 
    def climb(self):        
        self.on_ladder = False
        for ladder in map1.ladder_list:
            if self.hero_rect.colliderect(ladder):
                self.on_ladder = True
                break
        if self.on_ladder:
            if self.list_key[pygame.K_w]:
                self.y -= 2
                self.play_animation(10 , 20 , self.list_climb)
            elif self.list_key[pygame.K_s]:
                self.y += 2
                self.play_animation(10 , 20 , self.list_climb)
                
                
            
            
                
    

# Об'єкт - це те що створюється за інструкцією (інструкція - це клас у пайтоні)
main_hero = Hero(90, 625, 80, 80, "hero.png", 3)



