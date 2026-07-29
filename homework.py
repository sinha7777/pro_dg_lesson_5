import pygame
import time

pygame.init()

WIDTH = 600
HEIGHT = 600
TITLE = "animation"
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

father_img = pygame.image.load("fathersday.jpg")
father_image = pygame.transform.scale(father_img, (WIDTH, HEIGHT))

mother_img = pygame.image.load("mothersday.png")
mother_image = pygame.transform.scale(mother_img, (WIDTH, HEIGHT))

font = pygame.font.SysFont("Times New Roman", 60)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    screen.fill((255, 255, 255))
    screen.blit(father_image, (0, 0))
    text1 = font.render("Happy Father's Day!", True, (0, 0, 128))
    text2 = font.render("You're amazing!", True, (0, 128, 0))
    screen.blit(text1, (80, 220))
    screen.blit(text2, (150, 300))
    pygame.display.update()
    time.sleep(5)

    screen.fill((255, 255, 255))
    screen.blit(mother_image, (0, 0))
    text3 = font.render("Happy Mother's Day!", True, (255, 0, 128))
    text4 = font.render("We love you!", True, (128, 0, 128))
    screen.blit(text3, (60, 220))
    screen.blit(text4, (180, 300))
    pygame.display.update()
    time.sleep(5)
