import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions and setup
WIDTH = 900
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Retro Racer - 2 Player Edition")

clock = pygame.time.Clock()

# Color definitions
WHITE = (255, 255, 255)
BLACK = (10, 10, 15)
DARK_GRAY = (35, 35, 40)
LIGHT_GRAY = (170, 170, 170)
GREEN = (25, 115, 25)
YELLOW = (255, 210, 0)
RED = (240, 30, 30)
DARK_RED = (150, 10, 10)
BLUE = (30, 144, 255)
DARK_BLUE = (10, 10, 150)
CYAN = (0, 255, 255)
ORANGE = (255, 69, 0)
PURPLE = (148, 0, 211)

# Fonts
big_font = pygame.font.SysFont("impact", 65)
med_font = pygame.font.SysFont("arial", 26, bold=True)
small_font = pygame.font.SysFont("arial", 19, bold=True)

# Road positioning (Made a bit wider for 2 cars)
road_width = 460
road_x = (WIDTH - road_width) // 2

# Global variables
road_scroll = 0

def draw_text(text, font, color, x, y, center=False):
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surface, rect)

# Main Menu
def main_menu():
    blink_timer = 0
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return

        screen.fill((15, 15, 25))
        
        # Grid lines
        for i in range(0, WIDTH, 40):
            pygame.draw.line(screen, (25, 25, 40), (i, 0), (i, HEIGHT))
        for i in range(0, HEIGHT, 40):
            pygame.draw.line(screen, (25, 25, 40), (0, i), (WIDTH, i))

        # Title
        pygame.draw.rect(screen, BLACK, (WIDTH//2 - 250, 100, 500, 100), border_radius=15)
        pygame.draw.rect(screen, YELLOW, (WIDTH//2 - 250, 100, 500, 100), width=3, border_radius=15)
        draw_text("RETRO RACER 2P", big_font, RED, WIDTH // 2, 145, center=True)
        draw_text("HEAD TO HEAD ARCADE", small_font, CYAN, WIDTH // 2, 220, center=True)

        # Controls Panels (Left and Right)
        # Player 1
        pygame.draw.rect(screen, (25, 25, 35), (80, 380, 320, 180), border_radius=10)
        pygame.draw.rect(screen, RED, (80, 380, 320, 180), width=2, border_radius=10)
        draw_text("PLAYER 1 (RED CAR)", small_font, RED, 240, 400, center=True)
        draw_text("Controls: W, A, S, D", small_font, WHITE, 240, 440, center=True)
        draw_text("Boost: SPACEBAR", small_font, WHITE, 240, 480, center=True)

        # Player 2
        pygame.draw.rect(screen, (25, 25, 35), (500, 380, 320, 180), border_radius=10)
        pygame.draw.rect(screen, BLUE, (500, 380, 320, 180), width=2, border_radius=10)
        draw_text("PLAYER 2 (BLUE CAR)", small_font, BLUE, 660, 400, center=True)
        draw_text("Controls: Arrow Keys", small_font, WHITE, 660, 440, center=True)
        draw_text("Boost: ENTER KEY", small_font, WHITE, 660, 480, center=True)

        # Blinking Start Text
        blink_timer += 1
        if (blink_timer // 25) % 2 == 0:
            draw_text("PRESS ENTER TO START THE RACE", med_font, WHITE, WIDTH // 2, 310, center=True)

        pygame.display.flip()

# Game over screen with winner announcement
def game_over_screen(winner_text, final_score):
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return

        screen.fill((10, 10, 15))
        draw_text("RACE OVER", big_font, RED, WIDTH // 2, 180, center=True)
        
        # Show who won
        win_color = RED if "PLAYER 1" in winner_text else BLUE
        pygame.draw.rect(screen, (20, 20, 30), (WIDTH//2 - 250, 260, 500, 140), border_radius=10)
        draw_text(winner_text, med_font, win_color, WIDTH // 2, 300, center=True)
        draw_text(f"DISTANCE SCORE: {int(final_score)}", small_font, WHITE, WIDTH // 2, 350, center=True)
        
        draw_text("Press Enter to Restart", small_font, LIGHT_GRAY, WIDTH // 2, 480, center=True)
        
        pygame.display.flip()

# Car drawing function
def draw_detailed_car(x, y, w, h, body_color, is_player=False, braking=False):
    glow_color = ORANGE if is_player else body_color
    glow_surf = pygame.Surface((w + 20, h + 20), pygame.SRCALPHA)
    pygame.draw.rect(glow_surf, (*glow_color, 45), (0, 0, w + 20, h + 20), border_radius=15)
    screen.blit(glow_surf, (x - 10, y - 10))

    # Wheels
    wheel_w = 8
    wheel_h = 18
    pygame.draw.rect(screen, BLACK, (x - wheel_w + 3, y + 10, wheel_w, wheel_h), border_radius=3)
    pygame.draw.rect(screen, BLACK, (x + w - 3, y + 10, wheel_w, wheel_h), border_radius=3)
    pygame.draw.rect(screen, BLACK, (x - wheel_w + 3, y + h - 25, wheel_w, wheel_h), border_radius=3)
    pygame.draw.rect(screen, BLACK, (x + w - 3, y + h - 25, wheel_w, wheel_h), border_radius=3)

    # Body
    pygame.draw.rect(screen, body_color, (x, y, w, h), border_radius=10)
    pygame.draw.rect(screen, BLACK, (x + 6, y + 20, w - 12, h - 45), border_radius=5)
    pygame.draw.rect(screen, (150, 230, 255), (x + 8, y + 22, w - 16, 15), border_radius=3)
    pygame.draw.rect(screen, (100, 180, 220), (x + 10, y + h - 38, w - 20, 8), border_radius=2)

    # Tail/Head lights
    if is_player:
        t_color = (255, 0, 0) if braking else (150, 10, 10)
        pygame.draw.rect(screen, t_color, (x + 4, y + h - 5, 10, 4), border_radius=1)
        pygame.draw.rect(screen, t_color, (x + w - 14, y + h - 5, 10, 4), border_radius=1)
    else:
        pygame.draw.circle(screen, WHITE, (x + 8, y + 5), 4)
        pygame.draw.circle(screen, WHITE, (x + w - 8, y + 5), 4)
        pygame.draw.rect(screen, BLACK, (x - 2, y + h - 4, w + 4, 4))

# Main gameplay loop
def play_game():
    global road_scroll

    car_w, car_h = 50, 95

    # Player 1 Variables (Red)
    p1_x = road_x + 50
    p1_y = HEIGHT - 150
    p1_speed = 0
    p1_nitro = 100
    p1_braking = False

    # Player 2 Variables (Blue)
    p2_x = road_x + road_width - 100
    p2_y = HEIGHT - 150
    p2_speed = 0
    p2_nitro = 100
    p2_braking = False

    max_speed = 13

    # Enemies
    traffic_cars = []
    spawn_timer = 0

    score = 0
    paused = False

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = not paused

        if paused:
            draw_text("PAUSED", big_font, WHITE, WIDTH // 2, HEIGHT // 2, center=True)
            pygame.display.flip()
            continue

        keys = pygame.key.get_pressed()

        # ---------------- PLAYER 1 CONTROLS (WASD) ----------------
        p1_braking = False
        if keys[pygame.K_w]:
            p1_speed += 0.2
        elif keys[pygame.K_s]:
            p1_speed -= 0.35
            p1_braking = True
        else:
            p1_speed -= 0.1

        p1_using_nitro = False
        if keys[pygame.K_SPACE] and p1_nitro > 0:
            p1_using_nitro = True
            p1_speed = max_speed + 4
            p1_nitro -= 1.2
        else:
            if p1_nitro < 100: p1_nitro += 0.15

        if p1_speed > max_speed and not p1_using_nitro: p1_speed = max_speed
        if p1_speed < 0: p1_speed = 0

        if keys[pygame.K_a]: p1_x -= 6
        if keys[pygame.K_d]: p1_x += 6

        # ---------------- PLAYER 2 CONTROLS (ARROWS) ----------------
        p2_braking = False
        if keys[pygame.K_UP]:
            p2_speed += 0.2
        elif keys[pygame.K_DOWN]:
            p2_speed -= 0.35
            p2_braking = True
        else:
            p2_speed -= 0.1

        p2_using_nitro = False
        if keys[pygame.K_RETURN] and p2_nitro > 0:
            p2_using_nitro = True
            p2_speed = max_speed + 4
            p2_nitro -= 1.2
        else:
            if p2_nitro < 100: p2_nitro += 0.15

        if p2_speed > max_speed and not p2_using_nitro: p2_speed = max_speed
        if p2_speed < 0: p2_speed = 0

        if keys[pygame.K_LEFT]: p2_x -= 6
        if keys[pygame.K_RIGHT]: p2_x += 6

        # ---------------- ROAD BOUNDS FOR BOTH ----------------
        if p1_x < road_x + 15: p1_x = road_x + 15
        if p1_x > road_x + road_width - car_w - 15: p1_x = road_x + road_width - car_w - 15
        
        if p2_x < road_x + 15: p2_x = road_x + 15
        if p2_x > road_x + road_width - car_w - 15: p2_x = road_x + road_width - car_w - 15

        # ---------------- TRAFFIC MANAGEMENT ----------------
        # Base world speed on the average speed of both players to keep scrolling smooth
        world_speed = (p1_speed + p2_speed) / 2

        spawn_timer += 1
        if spawn_timer > 40:
            spawn_timer = 0
            traffic_cars.append({
                "x": random.randint(road_x + 20, road_x + road_width - 70),
                "y": -110,
                "w": 50,
                "h": 95,
                "speed": random.randint(3, 6),
                "color": random.choice([YELLOW, PURPLE, CYAN])
            })

        p1_rect = pygame.Rect(p1_x, p1_y, car_w, car_h)
        p2_rect = pygame.Rect(p2_x, p2_y, car_w, car_h)

        # Update traffic and check collisions
        for car in traffic_cars[:]:
            car["y"] += car["speed"] + (world_speed * 0.45)

            if car["y"] > HEIGHT + 60:
                traffic_cars.remove(car)

            car_rect = pygame.Rect(car["x"], car["y"], car["w"], car["h"])
            
            # Check if Player 1 crashes
            if p1_rect.colliderect(car_rect):
                screen.fill(RED)
                pygame.display.flip()
                pygame.time.delay(500)
                return game_over_screen("PLAYER 2 (BLUE) WINS! P1 Crashed.", score)

            # Check if Player 2 crashes
            if p2_rect.colliderect(car_rect):
                screen.fill(BLUE)
                pygame.display.flip()
                pygame.time.delay(500)
                return game_over_screen("PLAYER 1 (RED) WINS! P2 Crashed.", score)

        # Check if players crash into each other
        if p1_rect.colliderect(p2_rect):
            screen.fill(YELLOW)
            pygame.display.flip()
            pygame.time.delay(500)
            return game_over_screen("MUTUAL CRASH! No Winners.", score)

        score += world_speed * 0.1
        road_scroll += world_speed * 1.3

        # ---------------- RENDERING ----------------
        screen.fill(GREEN)

        # Asphalt Road
        pygame.draw.rect(screen, DARK_GRAY, (road_x, 0, road_width, HEIGHT))
        
        # Red/White Curbs
        curb_w = 12
        pygame.draw.rect(screen, WHITE, (road_x - curb_w, 0, curb_w, HEIGHT))
        pygame.draw.rect(screen, WHITE, (road_x + road_width, 0, curb_w, HEIGHT))
        for y in range(-60, HEIGHT, 60):
            cy = y + (road_scroll % 60)
            pygame.draw.rect(screen, RED, (road_x - curb_w, cy, curb_w, 30))
            pygame.draw.rect(screen, RED, (road_x + road_width, cy, curb_w, 30))

        # Yellow Center Lines
        center_x = WIDTH // 2
        for y in range(-50, HEIGHT, 80):
            ly = y + (road_scroll % 80)
            pygame.draw.rect(screen, YELLOW, (center_x - 4, ly, 8, 40))

        # Draw Traffic
        for car in traffic_cars:
            draw_detailed_car(car["x"], car["y"], car["w"], car["h"], car["color"], is_player=False)

        # Draw Both Players
        draw_detailed_car(p1_x, p1_y, car_w, car_h, RED, is_player=True, braking=p1_braking)
        draw_detailed_car(p2_x, p2_y, car_w, car_h, BLUE, is_player=True, braking=p2_braking)

        # ---------------- TWO PLAYER HUDs ----------------
        # Player 1 HUD (Left side)
        pygame.draw.rect(screen, BLACK, (15, 15, 200, 110), border_radius=8)
        pygame.draw.rect(screen, RED, (15, 15, 200, 110), width=2, border_radius=8)
        draw_text("P1 (RED)", small_font, RED, 25, 25)
        draw_text(f"SPEED: {int(p1_speed * 16)} MPH", small_font, WHITE, 25, 50)
        pygame.draw.rect(screen, DARK_GRAY, (25, 85, 100, 12), border_radius=4)
        pygame.draw.rect(screen, ORANGE, (25, 85, int(p1_nitro * 1.0), 12), border_radius=4)

        # Player 2 HUD (Right side)
        pygame.draw.rect(screen, BLACK, (WIDTH - 215, 15, 200, 110), border_radius=8)
        pygame.draw.rect(screen, BLUE, (WIDTH - 215, 15, 200, 110), width=2, border_radius=8)
        draw_text("P2 (BLUE)", small_font, BLUE, WIDTH - 205, 25)
        draw_text(f"SPEED: {int(p2_speed * 16)} MPH", small_font, WHITE, WIDTH - 205, 50)
        pygame.draw.rect(screen, DARK_GRAY, (WIDTH - 205, 85, 100, 12), border_radius=4)
        pygame.draw.rect(screen, CYAN, (WIDTH - 205, 85, int(p2_nitro * 1.0), 12), border_radius=4)

        # Shared Distance Score in the top middle
        pygame.draw.rect(screen, BLACK, (WIDTH//2 - 75, 15, 150, 40), border_radius=5)
        draw_text(f"SCORE: {int(score)}", small_font, YELLOW, WIDTH // 2, 35, center=True)

        pygame.display.flip()

# Execution root
while True:
    main_menu()
    play_game()