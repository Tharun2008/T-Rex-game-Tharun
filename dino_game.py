import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dinosaur Game")

dino_img = pygame.image.load('dino.png')
dino_rect = dino_img.get_rect()
dino_rect.x = 50
dino_rect.y = 300

obstacle_img = pygame.image.load('cactus.png')
obstacle_rect = obstacle_img.get_rect()
obstacle_rect.x = WIDTH
obstacle_rect.y = 320

jumping, vel = False, 0
score = 0
font = pygame.font.SysFont('Arial', 24)

run = True
while run:
    win.fill((255, 255, 255)) 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN and not jumping:
            if event.key == pygame.K_SPACE:
                jumping = True
                vel = -15

    if jumping:
        dino_rect.y += vel
        vel += 1
        if dino_rect.y >= 300:
            dino_rect.y = 300
            jumping = False

    obstacle_rect.x -= 10
    if obstacle_rect.x < -obstacle_rect.width:
        obstacle_rect.x = WIDTH
        score += 1

    if dino_rect.colliderect(obstacle_rect):
        run = False 

    win.blit(dino_img, dino_rect)
    win.blit(obstacle_img, obstacle_rect)
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    win.blit(score_text, (10, 10))

    pygame.display.update()
    pygame.time.delay(30)

pygame.quit()
