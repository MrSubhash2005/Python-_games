import pygame
import random
import sys

# Initialize pygame
pygame.init()

# ============ WINDOW SETTINGS ============
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐤 Flappy Bird by Nitin")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)

# ============ COLORS ============
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)

# ============ GAME VARIABLES ============
gravity = 0.5
bird_movement = 0
bird_y = HEIGHT // 2
bird_x = 100
pipe_width = 70
pipe_gap = 150
pipe_speed = 4

pipes = []
score = 0
game_active = True

# ============ FUNCTIONS ============

def create_pipe():
    """Generate a new pipe (top and bottom)"""
    height = random.randint(100, 400)
    top_pipe = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom_pipe = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top_pipe, bottom_pipe

def move_pipes(pipes):
    """Move pipes left"""
    for pipe in pipes:
        pipe.centerx -= pipe_speed
    return [p for p in pipes if p.right > 0]  # remove off-screen pipes

def draw_pipes(pipes):
    """Draw all pipes"""
    for pipe in pipes:
        if pipe.bottom >= HEIGHT:
            pygame.draw.rect(screen, GREEN, pipe)
        else:
            pygame.draw.rect(screen, GREEN, pipe)

def check_collision(pipes):
    """Check for collisions"""
    bird_rect = pygame.Rect(bird_x - 15, bird_y - 15, 30, 30)
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return False
    if bird_y >= HEIGHT - 20 or bird_y <= 0:
        return False
    return True

def show_text(text, size, color, y):
    """Display text centered"""
    font_obj = pygame.font.Font(None, size)
    surf = font_obj.render(text, True, color)
    rect = surf.get_rect(center=(WIDTH/2, y))
    screen.blit(surf, rect)

def restart_game():
    """Reset all variables"""
    global bird_y, bird_movement, pipes, score, game_active
    bird_y = HEIGHT // 2
    bird_movement = 0
    pipes = []
    score = 0
    game_active = True

# ============ GAME LOOP ============
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1500)  # every 1.5s

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                bird_movement = -8
            if event.key == pygame.K_SPACE and not game_active:
                restart_game()
        if event.type == SPAWNPIPE and game_active:
            pipes.extend(create_pipe())

    # ============ GAME LOGIC ============
    screen.fill(BLUE)

    if game_active:
        # Bird movement
        bird_movement += gravity
        bird_y += bird_movement

        # Draw bird
        pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), 15)

        # Pipes
        pipes = move_pipes(pipes)
        draw_pipes(pipes)

        # Collision check
        game_active = check_collision(pipes)

        # Score
        for pipe in pipes:
            if pipe.centerx == bird_x:
                score += 0.5  # passes one gap (top+bottom)
        show_text(f"Score: {int(score)}", 40, WHITE, 50)

    else:
        show_text("Game Over!", 60, WHITE, HEIGHT//2 - 40)
        show_text(f"Score: {int(score)}", 40, WHITE, HEIGHT//2 + 10)
        show_text("Press SPACE to Restart", 30, WHITE, HEIGHT//2 + 60)

    pygame.display.update()
    clock.tick(60)
