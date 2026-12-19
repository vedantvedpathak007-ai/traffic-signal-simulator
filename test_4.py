import pygame
import time

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Adaptive Traffic Signal Simulator")
clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (245, 245, 245)
GRAY = (120, 120, 120)
BLACK = (10, 10, 10)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLUE = (30, 144, 255)
DIVIDER = (255, 200, 0)

font = pygame.font.SysFont(None, 22)

# ---------------- DATA ----------------
roads = ["North", "East", "South", "West"]
vehicles = [8, 4, 6, 3]

current_green = 0
signal_state = "GREEN"

state_start = time.time()
last_vehicle_pass = time.time()

BASE_GREEN = 5
FACTOR = 0.7
YELLOW_TIME = 2

vehicle_positions = {0: [], 1: [], 2: [], 3: []}

# ---------------- CENTER CALCULATION ----------------
CX, CY = WIDTH // 2, HEIGHT // 2
ROAD_WIDTH = 160
LANE_OFFSET = 20

# ---------------- DRAW ROADS (CENTERED) ----------------
def draw_roads():
    # Vertical road
    pygame.draw.rect(
        screen, GRAY,
        (CX - ROAD_WIDTH // 2, 0, ROAD_WIDTH, HEIGHT)
    )

    # Horizontal road
    pygame.draw.rect(
        screen, GRAY,
        (0, CY - ROAD_WIDTH // 2, WIDTH, ROAD_WIDTH)
    )

    # Dividers
    pygame.draw.line(screen, DIVIDER, (CX - 5, 0), (CX - 5, HEIGHT), 3)
    pygame.draw.line(screen, DIVIDER, (CX + 5, 0), (CX + 5, HEIGHT), 3)

    pygame.draw.line(screen, DIVIDER, (0, CY - 5), (WIDTH, CY - 5), 3)
    pygame.draw.line(screen, DIVIDER, (0, CY + 5), (WIDTH, CY + 5), 3)

# ---------------- SIGNAL ----------------
def draw_signal(x, y, active):
    pygame.draw.rect(screen, BLACK, (x, y, 32, 96), border_radius=6)
    pygame.draw.circle(screen, RED if not active else (120,0,0), (x+16, y+16), 6)
    pygame.draw.circle(screen, GREEN if active else (0,120,0), (x+16, y+80), 6)

def draw_signals():
    positions = [
        (CX - 16, CY - 140),   # North
        (CX + 120, CY - 16),   # East
        (CX - 16, CY + 80),    # South
        (CX - 140, CY - 16)    # West
    ]

    for i in range(4):
        draw_signal(
            positions[i][0],
            positions[i][1],
            i == current_green
        )

# ---------------- VEHICLE COUNTS ----------------
def draw_vehicle_counts():
    positions = [
        (CX - 40, 10),
        (WIDTH - 140, CY - 10),
        (CX - 40, HEIGHT - 30),
        (10, CY - 10)
    ]
    for i in range(4):
        screen.blit(
            font.render(f"{roads[i]}: {vehicles[i]}", True, BLACK),
            positions[i]
        )

# ---------------- SPAWN VEHICLES ----------------
def spawn_vehicle(road):
    if road == 0: return [CX - LANE_OFFSET, -30]
    if road == 2: return [CX + LANE_OFFSET, HEIGHT + 30]
    if road == 3: return [-30, CY - LANE_OFFSET]
    if road == 1: return [WIDTH + 30, CY + LANE_OFFSET]

# ---------------- MOVE VEHICLES ----------------
def update_vehicles():
    speed = 2
    for road in range(4):
        if len(vehicle_positions[road]) < vehicles[road]:
            vehicle_positions[road].append(spawn_vehicle(road))

        for pos in vehicle_positions[road][:]:
            if road == 0 and current_green == 0:
                pos[1] += speed
            elif road == 2 and current_green == 2:
                pos[1] -= speed
            elif road == 3 and current_green == 3:
                pos[0] += speed
            elif road == 1 and current_green == 1:
                pos[0] -= speed

            pygame.draw.rect(screen, BLUE, (*pos, 18, 28))

            if pos[0] < -60 or pos[0] > WIDTH+60 or pos[1] < -60 or pos[1] > HEIGHT+60:
                vehicle_positions[road].remove(pos)

# ---------------- GRAPH (VISIBLE, TOP-RIGHT) ----------------
def draw_vehicle_graph():
    gx, gy = WIDTH - 170, 50
    gw, gh = 140, 200

    pygame.draw.rect(screen, BLACK, (gx, gy, gw, gh), 2)

    scale = 15
    bar_w = 20

    for i in range(4):
        h = min(vehicles[i] * scale, gh - 40)
        x = gx + 15 + i * (bar_w + 10)
        y = gy + gh - h - 20

        pygame.draw.rect(screen, BLUE, (x, y, bar_w, h))
        screen.blit(font.render(roads[i][0], True, BLACK), (x + 5, gy + gh - 18))

    screen.blit(font.render("Traffic", True, BLACK), (gx + 40, gy - 20))

# ---------------- SIGNAL LOGIC ----------------
def calculate_green_time(road):
    return BASE_GREEN + vehicles[road] * FACTOR

def choose_next_green():
    return vehicles.index(max(vehicles))

def reset_cycle():
    global state_start, last_vehicle_pass
    state_start = time.time()
    last_vehicle_pass = time.time()

# ---------------- MAIN LOOP ----------------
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
            # Vehicle controls
            if event.key == pygame.K_w: vehicles[0] += 1
            if event.key == pygame.K_s and vehicles[0] > 0: vehicles[0] -= 1

            if event.key == pygame.K_d: vehicles[1] += 1
            if event.key == pygame.K_a and vehicles[1] > 0: vehicles[1] -= 1

            if event.key == pygame.K_i: vehicles[2] += 1
            if event.key == pygame.K_k and vehicles[2] > 0: vehicles[2] -= 1

            if event.key == pygame.K_l: vehicles[3] += 1
            if event.key == pygame.K_j and vehicles[3] > 0: vehicles[3] -= 1

            if event.key == pygame.K_ESCAPE:
                running = False

    # Signal timing
    if signal_state == "GREEN" and time.time() - last_vehicle_pass >= 1:
        if vehicles[current_green] > 0:
            vehicles[current_green] -= 1
        last_vehicle_pass = time.time()

    if signal_state == "GREEN" and time.time() - state_start >= green_duration:
        signal_state = "YELLOW"
        state_start = time.time()

    elif signal_state == "YELLOW" and time.time() - state_start >= YELLOW_TIME:
        current_green = choose_next_green()
        green_duration = calculate_green_time(current_green)
        signal_state = "GREEN"
        reset_cycle()

    draw_signals()
    draw_vehicle_counts()
    update_vehicles()
    draw_vehicle_graph()

    pygame.display.update()

pygame.quit()


