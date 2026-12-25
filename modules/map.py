import pygame, pytmx, os
from .settings import *
class Map:
    def __init__(self, name):
        path = os.path.join(__file__,"..","..","tilemaps", name)
        path = os.path.abspath(path)
        self.TILEMAP = pytmx.load_pygame(path)
        self.HEIGHT = self.TILEMAP.tileheight
        self.WIDTH = self.TILEMAP.tilewidth
        self.create_collision()
        self.enemy_list = []
        
    def show(self):
        for layer in self.TILEMAP.visible_layers:
            if layer.name != "collision" and layer.name != "ladderCollision":
                for x, y, tile in layer:
                    if tile != 0:
                        image = self.TILEMAP.get_tile_image_by_gid(tile)
                        screen.blit(image,(x*self.WIDTH,y*self.HEIGHT))
                        
    def create_collision(self):
        self.collision_list = []
        self.ladder_list = []
        # get_layer_by_name - метод дозволяє отримати слой за його назвою
        layer = self.TILEMAP.get_layer_by_name('collision')
        for object in layer:
        
            # Rect - класс за допомогою якого створюются 
            # квадрити (прямокутники) у pygame
            rect = pygame.Rect(object.x, object.y, object.width, object.height)
        
            self.collision_list.append(rect)
        ladder = self.TILEMAP.get_layer_by_name('ladderCollision')
        for object in ladder:
            rect = pygame.Rect(object.x , object.y , object.width , object.height)
            self.ladder_list.append(rect)
            

map1 = Map("level1.tmx")

