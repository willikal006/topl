from datetime import time

import pygame

# setup pygame window
pygame.init() # background start
screen_size = (800, 600)
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("Square")

#square stuff
square_position = [400, 300, 50, 50]
square_color = (255, 0, 0)

#GAME LOOP
runing = True
while runing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.key == pygame.keydown:
            if event.key == pygame.K_s:
                square_position = [1] += 10

    #change to make
    current_time = time.time()
    elapsed_time = current_time
    if elapsed_time >=0.25:
        square_color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
        start_time = time.time()

    pygame.draw.rect(screen, square_color, square_position)
    #update the display
    pygame.display.update()


