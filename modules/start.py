import pygame
from .settings import screen
from .map import map1 
from .image import background
from .characters import main_hero
from .item import item_list
from .settings import font

# font.render - створюємо текст для відображення
# перший параметр - текст
# другий параметр - сгладжування
# третій параметр - колір тексту
win_text = font.render("Victory", True, 'green')

wasted_text = font.render("Wasted", True, "red")

def start_game(difficulty):
    if difficulty == "easy":
        main_hero.max_hearts = 5
    if difficulty == "medium":
        main_hero.max_hearts = 3
    if difficulty == "hard":
        main_hero.max_hearts = 1
    main_hero.count_hearts = main_hero.max_hearts
        
    win_rect = pygame.Rect(1450, 600 , 50, 50)
    pygame.draw.rect(screen, "orange", win_rect)
    fps = pygame.time.Clock()
    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # Перевіряємо подію натискання кнопки на клавіатурі
            elif event.type == pygame.KEYDOWN:

                # Перевіряємо яку конкретно кнопку натиснув користувач
                # В нашому випадку це кнопка f
                if event.key == pygame.K_f:

                    # Змінюємо властивість головного героя main_hero.is_hold_blaster
                    # за допомогою спеціального оператору not
                    # на протилежне значення (False -> True) (True -> False)
                    main_hero.is_hold_blaster = not main_hero.is_hold_blaster

        fps.tick(60)
        screen.fill((100, 255, 100))
        background.show_image()
        map1.show()
        
        main_hero.move()
        main_hero.show_image()
        main_hero.show_stats()
        
        for enemy in map1.enemy_list:
            enemy.animation()
            enemy.show_image()
        for item in item_list:
            item.show_image()
            item.check_collect()
            
        # for rect in map1.collision_list:
            # pygame.draw.rect(screen,"blue",rect)
        
        if main_hero.hero_rect.colliderect(win_rect) and main_hero.has_key:
            screen.fill("black")
            screen.blit(win_text, (390, 230))
        if main_hero.count_hearts <= 0:
            screen.fill("black")
            screen.blit(wasted_text, (400, 230))

        pygame.display.flip()
        
        
        