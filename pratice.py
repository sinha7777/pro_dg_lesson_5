import pygame
import time

pygame.init()

WIDTH = 600
HEIGHT = 600
TITLE = "Bulb Simulator"
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

img_off = pygame.image.load("offBlub.jpg")
image_off = pygame.transform.scale(img_off, (WIDTH, HEIGHT))

img_on = pygame.image.load("onBlub.png")
image_on = pygame.transform.scale(img_on, (WIDTH, HEIGHT))

font = pygame.font.SysFont("Times New Roman", 48)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    screen.fill((255, 255, 255))  # Clear previous image
    screen.blit(image_off, (0, 0))
    text_off = font.render("Bulb is OFF", True, (255, 0, 0))
    screen.blit(text_off, (180, 260))
    pygame.display.update()
    time.sleep(5)

    screen.fill((255, 255, 255))  # Clear previous image
    screen.blit(image_on, (0, 0))
    text_on = font.render("Bulb is ON", True, (0, 255, 0))
    screen.blit(text_on, (200, 260))
    pygame.display.update()
    time.sleep(5)
