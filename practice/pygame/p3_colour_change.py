"""
🔴 HARD · Exercise P3: Colour change
Task: the background changes to a random colour each time you press SPACE.

1. Copy the code from 03-PRACTICE.md, Exercise P3, below this box, and read "How it works".
2. Run it (terminal in the practice/pygame folder):
       python p3_colour_change.py
   Close the window to stop.
3. "Your turn": add the R / G / B keys from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Antigravity Color Catcher")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 44)
small_font = pygame.font.SysFont(None, 28)

PALETTE = [
    (255, 200, 0),   # Gold
    (80, 210, 140),  # Emerald
    (90, 165, 255),  # Sky Blue
    (255, 105, 135), # Coral Pink
]

score = 0
lives = 3
game_over = False
orb_color = PALETTE[0]
orb_radius = 22
orb_speed_y = 4.0


def spawn_orb() -> tuple[float, float, float, tuple[int, int, int]]:
    x = float(random.randint(orb_radius + 30, WIDTH - orb_radius - 30))
    y = float(-orb_radius)
    speed = float(random.randint(4, 7)) + min(score * 0.15, 5.0)
    color = random.choice(PALETTE)
    return x, y, speed, color


orb_x, orb_y, orb_speed_y, orb_color = spawn_orb()
basket = pygame.Rect(WIDTH // 2 - 60, HEIGHT - 50, 120, 22)
basket_speed = 8

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                # Cycle basket color like Exercise P3
                current_idx = PALETTE.index(basket_color) if "basket_color" in locals() else 0
                basket_color = PALETTE[(current_idx + 1) % len(PALETTE)]
            elif event.key == pygame.K_r and game_over:
                score = 0
                lives = 3
                game_over = False
                orb_x, orb_y, orb_speed_y, orb_color = spawn_orb()
                basket.centerx = WIDTH // 2

    if "basket_color" not in locals():
        basket_color = PALETTE[0]

    keys = pygame.key.get_pressed()
    if not game_over:
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            basket.x -= basket_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            basket.x += basket_speed

        basket.left = max(0, basket.left)
        basket.right = min(WIDTH, basket.right)

        orb_y += orb_speed_y
        orb_rect = pygame.Rect(
            int(orb_x - orb_radius),
            int(orb_y - orb_radius),
            orb_radius * 2,
            orb_radius * 2,
        )

        if orb_rect.colliderect(basket):
            score += 1
            orb_x, orb_y, orb_speed_y, orb_color = spawn_orb()
        elif orb_y - orb_radius > HEIGHT:
            lives -= 1
            if lives <= 0:
                lives = 0
                game_over = True
            else:
                orb_x, orb_y, orb_speed_y, orb_color = spawn_orb()

    screen.fill((22, 22, 34))

    pygame.draw.circle(screen, orb_color, (int(orb_x), int(orb_y)), orb_radius)
    pygame.draw.rect(screen, basket_color, basket, border_radius=8)

    hud = font.render(f"Score: {score}   Lives: {lives}", True, (240, 240, 248))
    screen.blit(hud, (20, 16))

    if not game_over:
        tip = small_font.render(
            "Move: Left/Right or A/D   |   SPACE: Switch basket colour",
            True,
            (170, 175, 198),
        )
        screen.blit(tip, (20, HEIGHT - 34))
    else:
        over_text = font.render("Game Over - Press R to Restart", True, (255, 110, 110))
        screen.blit(over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()