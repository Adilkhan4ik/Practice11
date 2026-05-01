import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 11 Snake")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (220, 40, 40)
YELLOW = (255, 220, 0)
BLUE = (50, 120, 255)

font = pygame.font.SysFont(None, 32)

snake = [(300, 300), (280, 300), (260, 300)]
direction = (CELL, 0)

score = 0
speed = 8

food_pos = None
food_weight = 1
food_spawn_time = 0
food_lifetime = 5000


def spawn_food():
    """Create food with random weight and reset timer."""
    global food_pos, food_weight, food_spawn_time

    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)

        if (x, y) not in snake:
            food_pos = (x, y)
            break

    food_weight = random.choice([1, 2, 3])
    food_spawn_time = pygame.time.get_ticks()


spawn_food()

running = True

while running:
    clock.tick(speed)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)
            elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                direction = (0, CELL)
            elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL, 0)
            elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])

    # Wall collision
    if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
        running = False

    # Self collision
    if new_head in snake:
        running = False

    snake.insert(0, new_head)

    # Food collision
    if new_head == food_pos:
        score += food_weight

        # Grow by food weight
        for _ in range(food_weight - 1):
            snake.append(snake[-1])

        spawn_food()

        # Increase speed gradually
        if score % 5 == 0:
            speed += 1
    else:
        snake.pop()

    # Food disappears after timer
    if pygame.time.get_ticks() - food_spawn_time > food_lifetime:
        spawn_food()

    # Draw snake
    for segment in snake:
        pygame.draw.rect(screen, GREEN, pygame.Rect(segment[0], segment[1], CELL, CELL))

    # Draw food
    food_color = RED if food_weight == 1 else YELLOW if food_weight == 2 else BLUE
    pygame.draw.rect(screen, food_color, pygame.Rect(food_pos[0], food_pos[1], CELL, CELL))

    # UI
    score_text = font.render(f"Score: {score}", True, WHITE)
    weight_text = font.render(f"Food weight: {food_weight}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(weight_text, (10, 40))

    pygame.display.flip()

pygame.quit()