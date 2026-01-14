import pygame
import random
pygame.init()
WIDTH, HEIGHT = 600,400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Color Change Game")
bg_color = (0, 0, 0)
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            bg_color = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )
    screen.fill(bg_color)
    pygame.display.update()
    clock.tick(60)
pygame.quit