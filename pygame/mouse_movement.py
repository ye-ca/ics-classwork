# pygame template

import pygame
import math

pygame.init()

WIDTH = 1920
HEIGHT = 1080
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

circle_x = 200
circle_y = 200
circle_radius = 50
mouse_x = 0
mouse_y = 0
left_click = False

# ---------------------------

def hypotenuse(x_1, y_1, x_2, y_2):
    deltay = y_2 - y_1
    deltax = x_2 - x_1
    answer = math.sqrt(deltay ** 2 + deltax ** 2)
    return(answer)

# ---------------------------
running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            print(event)
        elif event.type == pygame.MOUSEBUTTONUP:
            print(event)
        elif event.type == pygame.MOUSEMOTION:
            print(event)
            mouse_x, mouse_y = event.pos
            if event.buttons[0] == 1:
                left_click = True
            else:
                left_click = False

    # GAME STATE UPDATES
    dx, dy = pygame.mouse.get_rel()

    if left_click == True and hypotenuse(mouse_x, mouse_y, circle_x, circle_y) < circle_radius:
        circle_x += dx
        circle_y += dy

    # All game math and comparisons happen here

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), circle_radius)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(60)
    #---------------------------


pygame.quit()
