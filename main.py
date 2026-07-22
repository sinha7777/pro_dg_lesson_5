import pygame
import time
pygame.init()

WIDTH = 600
HEIGHT = 600
TITLE ="happy birthady animation"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

img1=pygame.image.load("bg1.jpg")
image1 = pygame.transform.scale(img1,(WIDTH,HEIGHT))

img2=pygame.image.load("bg2.jpg")
image2 = pygame.transform.scale(img2,(WIDTH,HEIGHT))

img3 = pygame.image.load("bg3.jpg")
image3 = pygame.transform.scale(img3,(WIDTH,HEIGHT))

while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill((255,255,255))
    screen.blit(image1,(0,0))

    font = pygame.font.SysFont("Times New Roman",72)

    text1 = font.render("happy",True,(0,0,0))
    text2 = font.render("birthday!",True,(0,0,0))

    screen.blit(text1,(210,180))
    screen.blit(text2,(160,264))

    pygame.display.update()
    time.sleep(1)

    screen.blit(image2,(0,0))
    
    text3 = font.render("God bless",True,(0,0,0))
    text4 = font.render("you!",True,(0,0,0))

    screen.blit(text3,(50,50))
    screen.blit(text4,(50,150))

    pygame.display.update()
    time.sleep(1)

    screen.blit(image3,(0,0))

    text5 = font.render("congratulations",True,(0,0,0))

    screen.blit(text5,(125,50))

    pygame.display.update()
    time.sleep(3)
    
    




