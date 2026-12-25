import pygame

#Ініціалізує усі шрифти, звуки та інше
pygame.init()

screen = pygame.display.set_mode((1500, 700))
pygame.display.set_caption("Game")

# Створюємо об'єкт з налаштуваннями шрифту
# перший параметр - назва шрифта
# другий параметр - розмір шрифта
font = pygame.font.Font(None, 300)
settings_font = pygame.font.Font(None, 100)
