"""
"""
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starfall Collector")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

BG = (20, 24, 42)
WHITE = (255, 255, 255)
PLAYER_COLOR = (70, 215, 255)
GOLD = (255, 210, 0)
HAZARD_COLOR = (255, 80, 95)

PLAYER_SPEED = 7


def make_star():
    return {
        "rect": pygame.Rect(random.randint(20, WIDTH - 44), -24, 24, 24),
        "speed": random.randint(3, 6),
    }


def make_hazard():
    return {
        "rect": pygame.Rect(random.randint(20, WIDTH - 52), -32, 32, 32),
        "speed": random.randint(4, 7),
    }


def reset_game():
    global player, score, lives, stars, hazards, timer
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 50)
    score = 0
    lives = 3
    stars = [make_star() for _ in range(3)]
    hazards = [make_hazard() for _ in range(2)]
    timer = 0


def draw_center(text, fnt, color, y):
    surf = fnt.render(text, True, color)
    screen.blit(surf, surf.get_rect(center=(WIDTH // 2, y)))


reset_game()
state = "start"
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())

        timer += 1
        if timer >= 40:
            timer = 0
            if len(stars) < 5:
                stars.append(make_star())
            if len(hazards) < 5:
                hazards.append(make_hazard())

        for s in stars[:]:
            s["rect"].y += s["speed"]
            if player.colliderect(s["rect"]):
                score += 1
                stars.remove(s)
            elif s["rect"].top > HEIGHT:
                stars.remove(s)

        for h in hazards[:]:
            h["rect"].y += h["speed"]
            if player.colliderect(h["rect"]):
                lives -= 1
                hazards.remove(h)
                if lives <= 0:
                    lives = 0
                    state = "game_over"
                    break
            elif h["rect"].top > HEIGHT:
                hazards.remove(h)

    screen.fill(BG)

    if state == "start":
        draw_center("STARFALL COLLECTOR", big_font, GOLD, 220)
        draw_center("Use Arrow Keys or WASD to move", font, WHITE, 300)
        draw_center("Press SPACE to start", font, PLAYER_COLOR, 360)

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
        for s in stars:
            pygame.draw.ellipse(screen, GOLD, s["rect"])
        for h in hazards:
            pygame.draw.rect(screen, HAZARD_COLOR, h["rect"], border_radius=5)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (15, 12))
        screen.blit(font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 130, 12))

    else:
        draw_center("GAME OVER", big_font, HAZARD_COLOR, 220)
        draw_center(f"Score: {score}", font, WHITE, 300)
        draw_center("Press SPACE to play again", font, PLAYER_COLOR, 360)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()