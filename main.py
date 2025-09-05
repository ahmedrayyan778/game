import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 800
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("arial", 32)

# Player setup
player_size = 50
player = pygame.Rect(WIDTH//2 - player_size//2, HEIGHT-80, player_size, player_size)
player_speed = 7

# Bullets
bullets = []
bullet_speed = 10

# Enemies
enemies = []
enemy_size = 50
enemy_speed = 3
enemy_spawn_delay = 30
enemy_timer = 0

# Score
score = 0

# Game states
running = True
game_over = False

# Functions
def draw_player():
    pygame.draw.rect(SCREEN, GREEN, player)

def draw_bullets():
    for bullet in bullets:
        pygame.draw.rect(SCREEN, WHITE, bullet)

def draw_enemies():
    for enemy in enemies:
        pygame.draw.rect(SCREEN, RED, enemy)

def display_text(text, size, x, y, color=WHITE):
    font_obj = pygame.font.SysFont("arial", size)
    label = font_obj.render(text, True, color)
    SCREEN.blit(label, (x, y))

# Main loop
while running:
    clock.tick(60)
    SCREEN.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullet = pygame.Rect(player.x + player_size//2 - 5, player.y, 10, 20)
                bullets.append(bullet)
            if event.key == pygame.K_RETURN and game_over:
                game_over = False
                enemies.clear()
                bullets.clear()
                score = 0

    keys = pygame.key.get_pressed()
    if not game_over:
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        # Update bullets
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.y < 0:
                bullets.remove(bullet)

        # Spawn enemies
        enemy_timer += 1
        if enemy_timer >= enemy_spawn_delay:
            enemy_timer = 0
            enemy = pygame.Rect(random.randint(0, WIDTH-enemy_size), 0, enemy_size, enemy_size)
            enemies.append(enemy)

        # Update enemies
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.y > HEIGHT:
                enemies.remove(enemy)

            if enemy.colliderect(player):
                game_over = True

        # Bullet collision with enemies
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.colliderect(enemy):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 1
                    break

        # Draw game objects
        draw_player()
        draw_bullets()
        draw_enemies()
        display_text(f"Score: {score}", 28, 10, 10)

    else:
        display_text("GAME OVER", 64, WIDTH//2 - 150, HEIGHT//2 - 50, RED)
        display_text(f"Final Score: {score}", 36, WIDTH//2 - 100, HEIGHT//2 + 30)
        display_text("Press Enter to Restart", 28, WIDTH//2 - 120, HEIGHT//2 + 80)

    pygame.display.flip()
