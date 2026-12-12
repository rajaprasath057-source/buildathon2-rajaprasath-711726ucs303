"""
🟡 MEDIUM · Exercise P2: Click counter
Task: count mouse clicks anywhere in the window, and show the count as text in the middle.

There is NO solution for this one: you write it. The starter code below already runs
(a dark window that you can close). Do the TODOs one at a time and run it after each one.

Run it (terminal in the practice/pygame folder):
    python p2_click_counter.py

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice P2. Give me one hint, not the answer."
"""
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Target Clicker Game")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 28)

score = 0
misses = 0
target_radius = 28
target_pos = (
    random.randint(target_radius + 20, WIDTH - target_radius - 20),
    random.randint(target_radius + 60, HEIGHT - target_radius - 20),
)


def new_target_pos(radius: int) -> tuple[int, int]:
    return (
        random.randint(radius + 20, WIDTH - radius - 20),
        random.randint(radius + 60, HEIGHT - radius - 20),
    )


def distance(p1: tuple[int, int], p2: tuple[int, int]) -> float:
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if distance(event.pos, target_pos) <= target_radius:
                score += 1
                target_pos = new_target_pos(target_radius)
            else:
                misses += 1
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            score = 0
            misses = 0
            target_pos = new_target_pos(target_radius)

    screen.fill((24, 24, 38))

    # Draw target
    pygame.draw.circle(screen, (255, 195, 0), target_pos, target_radius)
    pygame.draw.circle(screen, (255, 85, 85), target_pos, target_radius // 2)

    # Draw HUD
    hud_surf = font.render(f"Score: {score}   Misses: {misses}", True, (240, 240, 245))
    screen.blit(hud_surf, (20, 16))

    hint_surf = small_font.render("Click the target • Press R to reset", True, (170, 175, 195))
    screen.blit(hint_surf, (20, HEIGHT - 36))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()