import pygame, random
pygame.init()

# Setup
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# Colors
white = (255, 255, 255)
green = (0, 255, 0)
red = (255, 0, 0)

# Snake setup
snake_pos = [[100, 50]]
snake_dir = 'RIGHT'
food = [300, 200]
score = 0

def move(snake_pos, snake_dir):
    head = snake_pos[0][:]
    if snake_dir == 'UP': head[1] -= 10
    if snake_dir == 'DOWN': head[1] += 10
    if snake_dir == 'LEFT': head[0] -= 10
    if snake_dir == 'RIGHT': head[0] += 10
    snake_pos.insert(0, head)
    return snake_pos

def draw_snake():
    for pos in snake_pos:
        pygame.draw.rect(screen, green, pygame.Rect(pos[0], pos[1], 10, 10))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_dir != 'DOWN':
                snake_dir = 'UP'
            if event.key == pygame.K_DOWN and snake_dir != 'UP':
                snake_dir = 'DOWN'
            if event.key == pygame.K_LEFT and snake_dir != 'RIGHT':
                snake_dir = 'LEFT'
            if event.key == pygame.K_RIGHT and snake_dir != 'LEFT':
                snake_dir = 'RIGHT'

    snake_pos = move(snake_pos, snake_dir)

    if snake_pos[0] == food:
        score += 1
        food = [random.randrange(1, 59)*10, random.randrange(1, 39)*10]
    else:
        snake_pos.pop()

    if (snake_pos[0][0] < 0 or snake_pos[0][0] >= 600 or
        snake_pos[0][1] < 0 or snake_pos[0][1] >= 400 or
        snake_pos[0] in snake_pos[1:]):
        running = False

    screen.fill((0, 0, 0))
    draw_snake()
    pygame.draw.rect(screen, red, pygame.Rect(food[0], food[1], 10, 10))
    pygame.display.update()
    clock.tick(15)

pygame.quit()
