import pygame, os
from .settings import screen

class Sprite():
    def __init__(self, x: int, y: int, width: int, height: int, name: str):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.name = name
        self.image = self.load_image(self.name)
        self.image_counter = 0
    def play_animation(self, time, max_count, list_image, list_image_left = None):
            self.image_counter += 1
            if self.image_counter >= max_count:
                self.image_counter = 0
            if list_image_left and self.direction == "left":
                self.image = list_image_left[self.image_counter // time]
            else:
                self.image = list_image[self.image_counter // time]

    def load_image(self, image_name, flip_x = False):
        path = os.path.join(__file__, "..", "..", "images", image_name)
        path = os.path.abspath(path)
        image = pygame.image.load(path)
        image = pygame.transform.scale(image,  (self.width, self.height))
        if flip_x:
            image = pygame.transform.flip(image, True, False)
        return image 
    
    def show_image(self):
        screen.blit(self.image, (self.x, self.y))
        
    def create_animation_list(self,folder_name,count_image,flip = False):
        list_image = []
        for count in range(count_image):
            image = self.load_image(f'{folder_name}/{count}.png',flip)
            list_image.append(image)
        return list_image
background = Sprite(0, 0, 1500, 700, 'bg.png')        

