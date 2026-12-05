import pygame
import time
import random
import os

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
clock = pygame.time.Clock()

duplicate_cursor_img = pygame.image.load("cursor.png").convert_alpha()
duplicate_cursor_img = pygame.transform.smoothscale(
    duplicate_cursor_img,
    (28, 28)
)
irritation_img = pygame.image.load("irritation.png").convert_alpha()
coin_img = pygame.image.load("coin.png").convert_alpha()

irritation_img = pygame.transform.smoothscale(irritation_img, (40, 40))
coin_img = pygame.transform.smoothscale(coin_img, (32, 32))
history = []
maximum_history = 150

delay_frames = 90
difficulty = 0.03

font = pygame.font.SysFont(None, 50)
countdown_font = pygame.font.SysFont(None, 180)

start_time = time.time()
irritations = []
last_irritation = time.time()

bonus_points = 0

coin_rect = None
countdown_time = 3
game_started = False

walls = []

cell = 35
size = 24

for row in range(35):
    for col in range(60):

        if (
            (row * 7 + col * 11) % 5 == 0
            or
            (row * 13 + col * 3) % 17 == 0
        ):
            walls.append(
                pygame.Rect(
                    col * cell,
                    row * cell,
                    size,
                    size
                )
            )
while True:

    x = random.randint(50, screen.get_width() - 82)
    y = random.randint(50, screen.get_height() - 82)

    candidate = pygame.Rect(x, y, 32, 32)

    if not any(wall.colliderect(candidate) for wall in walls):
        coin_rect = candidate
        break
run = True

while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    current_position = pygame.mouse.get_pos()

    history.append(current_position)

    if len(history) > maximum_history:
        history.pop(0)

    if delay_frames > 10:
        delay_frames -= difficulty

    delay_index = max(0, len(history) - int(delay_frames))
    chaser_position = history[delay_index]

    elapsed = time.time() - start_time

    if elapsed >= countdown_time:
        game_started = True

    screen.fill((255, 255, 255))

    for wall in walls:
        pygame.draw.rect(screen, (20, 20, 20), wall)
    for irritation in irritations:
        screen.blit(irritation_img, irritation["rect"])

    screen.blit(coin_img, coin_rect)

    screen.blit(duplicate_cursor_img, chaser_position)

    mouse_pos = pygame.mouse.get_pos()
    if game_started and time.time() - last_irritation >= 3:

        irritations.append({
            "rect": pygame.Rect(
                mouse_pos[0] - 20,
                mouse_pos[1] - 20,
                40,
                40
            ),
            "born": time.time()
        })


        last_irritation = time.time()
    if game_started:
        for irritation in irritations:
            if (
                time.time() - irritation["born"] > 1
                and irritation["rect"].collidepoint(mouse_pos)
            ):
                run = False
        if any(wall.collidepoint(mouse_pos) for wall in walls):
            run = False

        chaser_rect = duplicate_cursor_img.get_rect(topleft=chaser_position)
        if coin_rect.collidepoint(mouse_pos):

            bonus_points += 10

            while True:

                x = random.randint(50, screen.get_width() - 82)
                y = random.randint(50, screen.get_height() - 82)

                candidate = pygame.Rect(x, y, 32, 32)

                blocked = any(
                    wall.colliderect(candidate)
                    for wall in walls
                )

                blocked = blocked or any(
                    irritation["rect"].colliderect(candidate)
                    for irritation in irritations
                )

                if not blocked:
                    coin_rect = candidate
                    break

        if chaser_rect.collidepoint(mouse_pos):
            run = False

    points = int(max(0, elapsed - countdown_time)) + bonus_points

    score_surface = font.render(
        f"{points} Points",
        True,
        (255, 0, 0)
    )

    score_rect = score_surface.get_rect(midtop=(screen.get_width() // 2, 15))

    screen.blit(score_surface, score_rect)

    if not game_started:

        count = max(1, countdown_time - int(elapsed))

        countdown_surface = countdown_font.render(
            str(count),
            True,
            (0, 120, 255)
        )

        countdown_rect = countdown_surface.get_rect(
            center=(
                screen.get_width() // 2,
                screen.get_height() // 2
            )
        )

        screen.blit(countdown_surface, countdown_rect)
       
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
os.system('cls')
print(f'Your score was: {points} Points!')