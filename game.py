import pygame, random
pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

# Game elements
player = pygame.Rect(250, 350, 100, 15)
ball = pygame.Rect(random.randint(20, 580), 0, 20, 20)
speed_y = 5
score = 0
font = pygame.font.Font(None, 36)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.move_ip(-7, 0)
    if keys[pygame.K_RIGHT] and player.right < 600:
        player.move_ip(7, 0)

    ball.move_ip(0, speed_y)
    if ball.bottom > 400:
        ball.x = random.randint(20, 580)
        ball.y = 0

    if player.colliderect(ball):
        score += 1
        ball.x = random.randint(20, 580)
        ball.y = 0

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), player)
    pygame.draw.ellipse(screen, (255, 0, 0), ball)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()

 
