import pygame
import time
from datetime import datetime

pygame.init()

WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Realistic Adaptive Traffic Signal Simulator")

# Colors
WHITE = (245, 245, 245)
GRAY = (120, 120, 120)
RED = (200, 0, 0)
GREEN = (0, 180, 0)
YELLOW = (255, 200, 0)
BLACK = (0, 0, 0)
BLUE = (30, 144, 255)
ORANGE = (255, 140, 0)

font = pygame.font.SysFont(None, 26)
big_font = pygame.font.SysFont(None, 34)

roads = ["North", "East", "South", "West"]
vehicles = [8, 4, 6, 3]

# Signal control
current_green = 0
next_green = 0
signal_state = "GREEN"

state_start = time.time()
last_vehicle_pass = time.time()

BASE_GREEN = 5
FACTOR = 0.7        # priority factor
YELLOW_TIME = 2

emergency_road = None
ambulance = None
clock = pygame.time.Clock()

# ---------- LOGGING ----------
def log_emergency(road):
    with open("emergency_log.txt", "a") as f:
        f.write(f"{datetime.now()} - Emergency on {roads[road]} Road\n")

# ---------- DRAW FUNCTIONS ----------
def draw_roads():
    pygame.draw.rect(screen, GRAY, (350, 0, 100, 800))
    pygame.draw.rect(screen, GRAY, (0, 350, 800, 100))

def draw_signals():
    colors = [RED, RED, RED, RED]
    if emergency_road is not None:
        colors[emergency_road] = GREEN
    else:
        if signal_state == "GREEN":
            colors[current_green] = GREEN
        elif signal_state == "YELLOW":
            colors[current_green] = YELLOW

    pos = [(400,180),(580,400),(400,620),(220,400)]
    for i in range(4):
        pygame.draw.circle(screen, colors[i], pos[i], 18)

def draw_cars():
    for i in range(4):
        for c in range(min(vehicles[i], 6)):
            if i == 0:
                pygame.draw.rect(screen, BLUE, (390, 80 + c*40, 20, 30))
            if i == 1:
                pygame.draw.rect(screen, BLUE, (720 - c*40, 390, 30, 20))
            if i == 2:
                pygame.draw.rect(screen, BLUE, (390, 720 - c*40, 20, 30))
            if i == 3:
                pygame.draw.rect(screen, BLUE, (80 + c*40, 390, 30, 20))

def draw_info():
    for i, road in enumerate(roads):
        screen.blit(font.render(f"{road}: {vehicles[i]}", True, BLACK),
                    (10, 10 + i*22))

    screen.blit(big_font.render(
        f"{signal_state} → {roads[current_green]}",
        True, BLACK), (260, 320))

# ---------- AMBULANCE ----------
def spawn_ambulance(road):
    if road == 0: return pygame.Rect(390, 0, 25, 40)
    if road == 1: return pygame.Rect(1000, 390, 40, 25)
    if road == 2: return pygame.Rect(390, 800, 25, 40)
    if road == 3: return pygame.Rect(0, 390, 40, 25)

def move_ambulance():
    global ambulance, emergency_road
    if emergency_road == 0: ambulance.y += 6
    if emergency_road == 1: ambulance.x -= 6
    if emergency_road == 2: ambulance.y -= 6
    if emergency_road == 3: ambulance.x += 6

    pygame.draw.rect(screen, ORANGE, ambulance)

    if not screen.get_rect().colliderect(ambulance):
        ambulance = None
        emergency_road = None
        reset_cycle()

# ---------- SIGNAL CONTROL ----------
def calculate_green_time(road):
    return BASE_GREEN + vehicles[road] * FACTOR

def choose_next_green():
    return vehicles.index(max(vehicles))

def reset_cycle():
    global state_start, last_vehicle_pass
    state_start = time.time()
    last_vehicle_pass = time.time()

# ---------- MAIN LOOP ----------
running = True
green_duration = calculate_green_time(current_green)

while running:
    clock.tick(60)
    screen.fill(WHITE)
    draw_roads()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # Vehicle control
            if event.key == pygame.K_w: vehicles[0] += 1
            if event.key == pygame.K_s and vehicles[0] > 0: vehicles[0] -= 1
            if event.key == pygame.K_d: vehicles[1] += 1
            if event.key == pygame.K_a and vehicles[1] > 0: vehicles[1] -= 1
            if event.key == pygame.K_i: vehicles[2] += 1
            if event.key == pygame.K_k and vehicles[2] > 0: vehicles[2] -= 1
            if event.key == pygame.K_l: vehicles[3] += 1
            if event.key == pygame.K_j and vehicles[3] > 0: vehicles[3] -= 1

            # Emergency
            if event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                emergency_road = event.key - pygame.K_1
                ambulance = spawn_ambulance(emergency_road)
                log_emergency(emergency_road)

            if event.key == pygame.K_ESCAPE:
                running = False

    # ---------- NORMAL OPERATION ----------
    if emergency_road is None:

        # Vehicle passing (1 per second)
        if signal_state == "GREEN":
            if time.time() - last_vehicle_pass >= 1:
                if vehicles[current_green] > 0:
                    vehicles[current_green] -= 1
                last_vehicle_pass = time.time()

        # Signal timing
        if signal_state == "GREEN":
            if time.time() - state_start >= green_duration:
                signal_state = "YELLOW"
                state_start = time.time()

        elif signal_state == "YELLOW":
            if time.time() - state_start >= YELLOW_TIME:
                current_green = choose_next_green()
                green_duration = calculate_green_time(current_green)
                signal_state = "GREEN"
                reset_cycle()

    draw_signals()
    draw_cars()

    if ambulance:
        move_ambulance()

    draw_info()
    pygame.display.update()

pygame.quit()
