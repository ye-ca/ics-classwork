# pygame template

import pygame


pygame.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

circle_x = 200
circle_speed_x = 0
circle_y = 200
circle_speed_y = 0

# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # find the numbers for W A S D

            # w - 119
            # a - 97
            # s - 115
            # d - 100
            if event.key == pygame.K_w:
                print("W was pressed")
            if event.key == pygame.K_a:
                print("A was pressed")
            if event.key == pygame.K_s:
                print("S was pressed")
            if event.key == pygame.K_d:
                print("D was pressed")

    # GAME STATE UPDATES
    keys = pygame.key.get_pressed()
    print(keys)

    if keys[pygame.K_w]:
        circle_speed_y -= 0.1
    if keys[pygame.K_a]:
        circle_speed_x -= 0.1
    if keys[pygame.K_s]:
        circle_speed_y += 0.1
    if keys[pygame.K_d]:
        circle_speed_x += 0.1

    # All game math and comparisons happen here

    circle_x += circle_x_speed
    circle_y += circle_y_speed

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), 30)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()
