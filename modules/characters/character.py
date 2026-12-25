from ..map import map1 
from ..image import Sprite
import pygame
from ..settings import screen

class Character(Sprite):
    def __init__(self, x, y, width, height, name, speed, direction = "right"):
        Sprite.__init__(self, x, y, width, height, name)
        self.speed = speed
        self.jump_counter = 0
        self.direction = direction
        self.can_crawl = False
        self.death = False
        
    def play_animation(self, time, max_count, list_image, list_image_left = None):
        self.image_counter += 1
        if self.image_counter >= max_count:
            self.image_counter = 0
        if list_image_left and self.direction == "left":
            self.image = list_image_left[self.image_counter // time]
        else:
            self.image = list_image[self.image_counter // time]
            
    def check_collision(self):
        self.hero_rect = pygame.Rect(self.x+15, self.y+15, self.width-30, self.height-15)
        if self.can_crawl:
            self.hero_rect = pygame.Rect(self.x+15, self.y+25, self.width-30, self.height-25)
        self.can_fall = True
        self.can_move_right = True
        self.can_move_left = True
        self.can_stand_up = True
        
        
        # pygame.draw.rect - задає колір прямокутника
        # Приймає три параметра:
        # 1. Єкран
        # 2. Колір прямокутника
        # 3. Прямокутник який фарбуємо
        
        # pygame.draw.rect(screen,"red", self.hero_rect)

        for platform in map1.collision_list:
            rect_top = pygame.Rect(platform.x + 6, platform.y, platform.width - 12, 1)
            rect_left = pygame.Rect(platform.x, platform.y + 3 , 1, platform.height - 6)
            rect_right = pygame.Rect(platform.x + platform.width, platform.y + 3, 1, platform.height - 6)
            rect_bottom = pygame.Rect(platform.x + 6, platform.y + platform.height, platform.width - 12 , 1)
            # pygame.draw.rect(screen,"green", rect_top)
            # pygame.draw.rect(screen,"green", rect_left)
            # pygame.draw.rect(screen,"green", rect_right)
            # pygame.draw.rect(screen,"green", rect_bottom)
            
            # colliderect - функція яка перевіряє чи доторкаються 
            # прямокутники один до одного
            if self.hero_rect.colliderect(rect_top):
                
                # Перемикаємо вимикач який відповідає
                # за дозвіл руху для персонажу
                self.can_fall = False
                self.y = platform.y - self.height + 1
            if self.hero_rect.colliderect(rect_left):
                self.can_move_right = False
            if self.hero_rect.colliderect(rect_right):
                self.can_move_left = False
            if self.hero_rect.colliderect(rect_bottom):
                self.jump_counter = 0 
                self.can_stand_up = False