from .characters import main_hero
import pygame
from .image import Sprite
class Item(Sprite):
    def check_collect(self):
        item_rect = pygame.Rect(self.x,self.y, self.width, self.height)
        
        if main_hero.hero_rect.colliderect(item_rect):
            item_list.remove(self)
            if "battery" in self.name and main_hero.battery_count < 5:
                main_hero.battery_count += 1
                main_hero.battery.image = main_hero.battery.list_animation[main_hero.battery_count]
            if "heart" in self.name and main_hero.count_hearts < main_hero.max_hearts:
                main_hero.count_hearts += 1
            if "key" in self.name:
                main_hero.has_key = True
            if 'protect' in self.name:
                main_hero.has_protect = True
item_list = [
    Item(790, 625, 25, 25, "heart.png"), 
    Item(375, 275, 25, 25, "heart.png"),
    Item(225, 625, 25, 25, "protect.png"),
    Item(350, 500, 50, 50, "battery1.png"),
    Item(450, 500, 50, 50, "battery2.png"),
    Item(325, 275, 25, 25, "key.png")
]
    