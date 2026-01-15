import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# ========== Window Setup ==========
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🔫 Shooting Game by Nitin")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# ========== Colors ==========
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)

# ========== Game Variables ==========
player_x = WIDTH // 2
player_y = HEIGHT - 50
player_speed = 6

bullets = []
targets = []
score = 0
missed = 0
game_active = True
spawn_timer = 0

# ========== Functions ==========

def draw_player(x, y):
    """Draw gun/player"""
    pygame.draw.rect(screen, BLUE, (x - 25, y, 50, 25))  # gun body
    pygame.draw.rect(screen, YELLOW, (x - 5, y - 15, 10, 15))  # gun barrel

def shoot(x, y):
    """Create a new bullet"""
    bullets.append(pygame.Rect(x - 3, y - 20, 6, 15))

def create_target():
    """Create a falling target"""
    x = random.randint(20, WIDTH - 40)
    y = random.randint(-100, -40)
    targets.append(pygame.Rect(x, y, 40, 40))

def draw_targets():
    """Draw all targets"""
    for t in targets:
        pygame.draw.rect(screen, RED, t)

def move_targets():
    """Move targets downward"""
    global missed
    for t in targets[:]:
        t.y += 4
        if t.y > HEIGHT:
            targets.remove(t)
            missed += 1  # target escaped

def move_bullets():
    """Move bullets upward"""
    for b in bullets[:]:
        b.y -= 10
        if b.y < 0:
            bullets.remove(b)

def check_collision():
    """Check bullet-target collisions"""
    global score
    for b in bullets[:]:
        for t in targets[:]:
            if b.colliderect(t):
                bullets.remove(b)
                targets.remove(t)
                score += 1
                break

def show_text(text, size, color, y):
    """Display text centered"""
    font_obj = pygame.font.Font(None, size)
    surf = font_obj.render(text, True, color)
    rect = surf.get_rect(center=(WIDTH / 2, y))
    screen.blit(surf, rect)

def restart_game():
    """Reset everything"""
    global score, missed, bullets, targets, game_active
    score = 0
    missed = 0
    bullets.clear()
    targets.clear()
    game_active = True

# ========== MAIN LOOP ==========
running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                shoot(player_x, player_y)
            if event.key == pygame.K_r and not game_active:
                restart_game()

    keys = pygame.key.get_pressed()
    if game_active:
        if keys[pygame.K_LEFT] and player_x > 30:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - 30:
            player_x += player_speed

        # Target spawning
        spawn_timer += 1
        if spawn_timer > 40:
            create_target()
            spawn_timer = 0

        # Move everything
        move_bullets()
        move_targets()
        check_collision()

        # Draw elements
        draw_player(player_x, player_y)
        for b in bullets:
            pygame.draw.rect(screen, GREEN, b)
        draw_targets()

        # Show score
        score_text = font.render(f"Score: {score}", True, WHITE)
        missed_text = font.render(f"Missed: {missed}", True, WHITE)
        screen.blit(score_text, (20, 20))
        screen.blit(missed_text, (20, 50))

        # Check for game over
        if missed >= 10:
            game_active = False

    else:
        show_text("GAME OVER!", 64, RED, HEIGHT // 2 - 50)
        show_text(f"Final Score: {score}", 48, WHITE, HEIGHT // 2)
        show_text("Press 'R' to Restart", 36, YELLOW, HEIGHT // 2 + 60)

    pygame.display.update()
    clock.tick(60)
