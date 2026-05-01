import pygame
import math

pygame.init()

WIDTH, HEIGHT = 900, 650
TOOLBAR_HEIGHT = 90

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 11 Paint")

canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill((255, 255, 255))

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

colors = [
    (0, 0, 0),
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 165, 0),
    (255, 255, 255)
]

current_color = BLACK
tool = "rect"
drawing = False
start_pos = None
brush_size = 3


def canvas_pos(pos):
    """Convert screen position to canvas position."""
    x, y = pos
    return x, y - TOOLBAR_HEIGHT


def on_canvas(pos):
    """Check if mouse is inside canvas area."""
    return pos[1] >= TOOLBAR_HEIGHT


def draw_button(rect, text, active=False):
    """Draw toolbar button."""
    color = (170, 220, 255) if active else (220, 220, 220)
    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)

    label = font.render(text, True, BLACK)
    screen.blit(label, label.get_rect(center=rect.center))


def draw_toolbar():
    """Draw toolbar with tools and colors."""
    pygame.draw.rect(screen, (240, 240, 240), (0, 0, WIDTH, TOOLBAR_HEIGHT))

    buttons = {
        "rect": pygame.Rect(10, 10, 80, 30),
        "circle": pygame.Rect(100, 10, 80, 30),
        "eraser": pygame.Rect(190, 10, 80, 30),
        "square": pygame.Rect(280, 10, 80, 30),
        "rtri": pygame.Rect(370, 10, 90, 30),
        "etri": pygame.Rect(470, 10, 90, 30),
        "rhombus": pygame.Rect(570, 10, 100, 30),
    }

    for name, rect in buttons.items():
        draw_button(rect, name, tool == name)

    x = 10
    y = 55

    for color in colors:
        rect = pygame.Rect(x, y, 30, 30)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)

        if color == current_color:
            pygame.draw.rect(screen, (0, 120, 255), rect, 4)

        x += 40

    return buttons


def draw_shape(surface, shape, start, end, color):
    """Draw selected shape on canvas."""
    x1, y1 = start
    x2, y2 = end

    if shape == "rect":
        rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
        pygame.draw.rect(surface, color, rect, brush_size)

    elif shape == "circle":
        radius = int(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2))
        pygame.draw.circle(surface, color, start, radius, brush_size)

    elif shape == "eraser":
        rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
        pygame.draw.rect(surface, WHITE, rect)

    elif shape == "square":
        side = min(abs(x2 - x1), abs(y2 - y1))

        if x2 < x1:
            x2 = x1 - side
        else:
            x2 = x1 + side

        if y2 < y1:
            y2 = y1 - side
        else:
            y2 = y1 + side

        rect = pygame.Rect(min(x1, x2), min(y1, y2), side, side)
        pygame.draw.rect(surface, color, rect, brush_size)

    elif shape == "rtri":
        points = [
            (x1, y1),
            (x1, y2),
            (x2, y2)
        ]
        pygame.draw.polygon(surface, color, points, brush_size)

    elif shape == "etri":
        side = abs(x2 - x1)
        height = int(side * math.sqrt(3) / 2)

        points = [
            (x1, y1 - height // 2),
            (x1 - side // 2, y1 + height // 2),
            (x1 + side // 2, y1 + height // 2)
        ]

        pygame.draw.polygon(surface, color, points, brush_size)

    elif shape == "rhombus":
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        points = [
            (cx, y1),
            (x2, cy),
            (cx, y2),
            (x1, cy)
        ]

        pygame.draw.polygon(surface, color, points, brush_size)


running = True

while running:
    clock.tick(60)

    screen.fill((200, 200, 200))
    screen.blit(canvas, (0, TOOLBAR_HEIGHT))

    buttons = draw_toolbar()

    # Live preview
    if drawing and start_pos and on_canvas(pygame.mouse.get_pos()):
        preview = canvas.copy()
        draw_shape(preview, tool, start_pos, canvas_pos(pygame.mouse.get_pos()), current_color)
        screen.blit(preview, (0, TOOLBAR_HEIGHT))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.pos[1] < TOOLBAR_HEIGHT:
                for name, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        tool = name

                x = 10
                y = 55

                for color in colors:
                    rect = pygame.Rect(x, y, 30, 30)
                    if rect.collidepoint(event.pos):
                        current_color = color
                    x += 40

            else:
                drawing = True
                start_pos = canvas_pos(event.pos)

        if event.type == pygame.MOUSEBUTTONUP:
            if drawing and on_canvas(event.pos):
                end_pos = canvas_pos(event.pos)
                draw_shape(canvas, tool, start_pos, end_pos, current_color)

            drawing = False
            start_pos = None

    pygame.display.flip()

pygame.quit()