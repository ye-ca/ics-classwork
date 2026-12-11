# pygame template

import pygame


pygame.init()
pygame.font.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

arial_font = pygame.font.SysFont('Arial', 50)
current_screen = "menu"

# ---------------------------
# Scene Functions
def menu():
    global running
    global current_screen
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.keydown

    # GAME STATE UPDATES
    # All game math and comparisons happen here


    # DRAWING
    screen.fill((25, 25, 255))  # always the first drawing command

    menu_text = arial_font.render("Main Menu", True, (255, 255, 255))
    menu_rect = menu_text.get_rect()
    
    x = WIDTH // 2 - menu_rect.width // 2
    y = HEIGHT // 2 - menu_rect.height // 2
    screen.blit(menu_text, (x, y))

def instructions():
    global running
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # GAME STATE UPDATES
    # All game math and comparisons happen here


    # DRAWING
    screen.fill((25, 25, 255))  # always the first drawing command

    menu_text = arial_font.render("Instructions", True, (255, 255, 255))
    menu_rect = menu_text.get_rect()
    
    x = WIDTH // 2 - menu_rect.width // 2
    y = HEIGHT // 2 - menu_rect.height // 2
    screen.blit(menu_text, (x, y))



# --------------------------
running = True
while running:
    # EVENT HANDLING
    menu()

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(60)
    #---------------------------


pygame.quit()
