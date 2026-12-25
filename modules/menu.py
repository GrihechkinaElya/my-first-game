import pygame
from .settings import screen,settings_font
from .image import Sprite
from .start import start_game
def open_menu():
    menu = Sprite(0, 0, 1500, 700, 'menu.png')
    start_rect = pygame.Rect(885, 390, 515, 115)
    exit_rect = pygame.Rect(885, 526, 354, 115)
    settings_rect = pygame.Rect(1268, 526, 123, 115)
    settings = False
    run = True
    close_button = Sprite(20, 20, 50, 50, "close.png")
    close_rect = pygame.Rect(20, 20, 50, 50)
    easy_rect = pygame.Rect(450 , 130, 600 , 120)
    medium_rect = pygame.Rect(450 , 290, 600 , 120)
    hard_rect = pygame.Rect(450 , 450, 600 , 120)
    difficulty = "normal"
    easy_text = settings_font.render('easy' , True , 'green' )
    medium_text = settings_font.render('medium' , True , 'yellow' )
    hard_text = settings_font.render('hard' , True , 'red' )
    
    
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if settings == False:
                    if exit_rect.collidepoint(event.pos):
                        run = False
                        
                        
                    # collidepoint - метод який перевіряє дотик
                    # прямокутника до точки
                    # event.pos - отримує точку з єкрана на яку
                    # натиснув користувач
                    if start_rect.collidepoint(event.pos): 
                        # закінчуємо ф-цію open_menu()
                        # та запускаємо ф-цію start_game()
                        return start_game(difficulty)
                    if settings_rect.collidepoint(event.pos):
                        settings = True
                else: 
                    if close_rect.collidepoint(event.pos):
                        settings = False
                    if easy_rect.collidepoint(event.pos):
                        difficulty = "easy"
                        settings = False
                    if medium_rect.collidepoint(event.pos):
                        difficulty = "normal"
                        settings = False
                    if hard_rect.collidepoint(event.pos):
                        difficulty = "hard"
                        settings = False

                

                
        menu.show_image()
        if settings == True:
            screen.fill("black")
            close_button.show_image()
            if difficulty == "easy":
                pygame.draw.rect(screen , 'green' , easy_rect , 12 , 10)
                screen.blit(easy_text , (650 , 160 ))
            else:
                pygame.draw.rect(screen , 'green' , easy_rect, 5 , 10)
                screen.blit(easy_text , (650 , 160 ))
            if difficulty == "medium":
                pygame.draw.rect(screen , 'yellow' , medium_rect, 12,10)
            else:
                pygame.draw.rect(screen , 'yellow' , medium_rect, 5,10)
            if difficulty == "hard":
                pygame.draw.rect(screen , 'red' , hard_rect,12,10)
            else:
                pygame.draw.rect(screen , 'red' , hard_rect,5,10)
            
            
            screen.blit(easy_text , (650 , 160 ))
            screen.blit(medium_text , (650 , 320 ))
            screen.blit(hard_text , (650 , 480 ))
            
        # pygame.draw.rect(screen,'red', start_rect)
        # pygame.draw.rect(screen,'red', exit_rect)
        # pygame.draw.rect(screen,'red', settings_rect)
        
        pygame.display.flip()

