import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 11 Racer")

clock = pygame.time.Clock()
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 40, 40)
BLUE = (40, 80, 220)
YELLOW = (255, 220, 0)
GREEN = (0, 200, 0)

font = pygame.font.SysFont(None, 32)

player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 90, 50, 70)
enemy = pygame.Rect(random.randint(40, WIDTH - 80), -100, 50, 70)

player_speed = 6
enemy_speed = 5

coins = []
coin_timer = 0
score = 0
coins_collected = 0
speed_up_every = 5


def spawn_coin():
    """Create a coin with random value."""
    value = random.choice([1, 2, 3])
    size = 18 + value * 4
    x = random.randint(30, WIDTH - 30)
    y = -30

    coin = {
        "rect": pygame.Rect(x, y, size, size),
        "value": value
    }
    coins.append(coin)


running = True

while running:
    clock.tick(FPS)
    screen.fill((40, 40, 40))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed

    # Move enemy
    enemy.y += enemy_speed

    if enemy.top > HEIGHT:
        enemy.x = random.randint(40, WIDTH - 80)
        enemy.y = -100

    # Collision with enemy
    if player.colliderect(enemy):
        running = False

    # Coin spawn
    coin_timer += 1
    if coin_timer > 45:
        spawn_coin()
        coin_timer = 0

    # Move and collect coins
    for coin in coins[:]:
        coin["rect"].y += 4

        if coin["rect"].top > HEIGHT:
            coins.remove(coin)

        elif player.colliderect(coin["rect"]):
            score += coin["value"]
            coins_collected += 1
            coins.remove(coin)

            # Increase enemy speed after every N coins
            if coins_collected % speed_up_every == 0:
                enemy_speed += 1

    # Draw road lines
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 4)

    # Draw player and enemy
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)

    # Draw coins
    for coin in coins:
        color = YELLOW if coin["value"] == 1 else GREEN if coin["value"] == 2 else WHITE
        pygame.draw.ellipse(screen, color, coin["rect"])

        value_text = font.render(str(coin["value"]), True, BLACK)
        screen.blit(value_text, value_text.get_rect(center=coin["rect"].center))

    # UI
    score_text = font.render(f"Score: {score}", True, WHITE)
    speed_text = font.render(f"Enemy speed: {enemy_speed}", True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(speed_text, (10, 40))

    pygame.display.flip()

pygame.quit()