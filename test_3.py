import pygame
import time
from datetime import datetime

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Adaptive Traffic Signal Simulator (Left-Side Driving)")
clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (245, 245, 245)
GRAY = (120, 120, 120)
BLACK = (10, 10, 10)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLUE = (30, 144, 255)
ORANGE = (255, 140, 0)

font = pygame.font.SysFont(None, 22)
big_font = pygame.font.SysFont(None, 32)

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

emergency_road = None
ambulance = None

# ---------------- LOGGING ----------------
def log_emergency(road):
    with open("emergency_log.txt", "a") as f:
        f.write(f"{datetime.now()} - Emergency on {roads[road]} Road\n")

# ---------------- DRAW ROAD ----------------
def draw_roads():
    pygame.draw.rect(screen, GRAY, (350, 0, 100, HEIGHT))
    pygame.draw.rect(screen, GRAY, (0, 350, WIDTH, 100))

# ---------------- SIGNAL (IMAGE STYLE) ----------------
def draw_traffic_signal_box(x, y, state, timer):
    pygame.draw.rect(screen, BLACK, (x, y, 40, 120), border_radius=6)

    pygame.draw.rect(screen, BLACK, (x, y - 28, 40, 24), border_radius=4)
    t = font.render(str(int(timer)), True, WHITE)
    screen.blit(t, (x + 12, y - 26))

    r, yel, g = (120,0,0), (120,120,0), (0,120,0)
    if state == "RED": r = RED
    elif state == "YELLOW": yel = YELLOW
    elif state == "GREEN": g = GREEN

    pygame.draw.circle(screen, r, (x + 20, y + 20), 9)
    pygame.draw.circle(screen, yel, (x + 20, y + 60), 9)
    pygame.draw.circle(screen, g, (x + 20, y + 100), 9)

def draw_signals():
    positions = [(300,200),(620,200),(620,520),(300,520)]

    for i in range(4):
        state = "RED"
        timer = 0
        if emergency_road == i:
            state = "GREEN"
        elif i == current_green:
            state = signal_state
            timer = max(0, green_duration - (time.time() - state_start))

        draw_traffic_signal_box(positions[i][0], positions[i][1], state, timer)

# ---------------- VEHICLE COUNTS ----------------
def draw_vehicle_counts():
    positions = [(360,20),(800,360),(360,740),(20,360)]
    for i in range(4):
        txt = font.render(f"{roads[i]}: {vehicles[i]}", True, BLACK)
        screen.blit(txt, positions[i])

# ---------------- VEHICLES (LEFT SIDE) ----------------
def draw_cars():
    for c in range(min(vehicles[0], 5)):
        pygame.draw.rect(screen, BLUE, (365, 80 + c*40, 20, 30))

    for c in range(min(vehicles[2], 5)):
        pygame.draw.rect(screen, BLUE, (415, 720 - c*40, 20, 30))

    for c in range(min(vehicles[3], 5)):
        pygame.draw.rect(screen, BLUE, (80 + c*40, 365, 30, 20))

    for c in range(min(vehicles[1], 5)):
        pygame.draw.rect(screen, BLUE, (720 - c*40, 415, 30, 20))

# ---------------- VEHICLE GRAPH ----------------
def draw_vehicle_graph():
    graph_x, graph_y = 820, 500
    graph_w, graph_h = 150, 250

    pygame.draw.rect(screen, BLACK, (graph_x, graph_y, graph_w, graph_h), 2)

    bar_w = 25
    scale = 15
    max_h = graph_h - 40

    for i in range(4):
        bar_h = min(vehicles[i] * scale, max_h)
        x = graph_x + 15 + i * (bar_w + 10)
        y = graph_y + graph_h - bar_h - 20

        pygame.draw.rect(screen, BLUE, (x, y, bar_w, bar_h))
        label = font.render(roads[i][0], True, BLACK)
        screen.blit(label, (x + 7, graph_y + graph_h - 18))

    title = font.render("Traffic Density", True, BLACK)
    screen.blit(title, (graph_x + 20, graph_y - 22))

# ---------------- AMBULANCE ----------------
def spawn_ambulance(road):
    if road == 0: return pygame.Rect(365, 0, 25, 40)
    if road == 1: return pygame.Rect(1000, 415, 40, 25)
    if road == 2: return pygame.Rect(415, 800, 25, 40)
    if road == 3: return pygame.Rect(0, 365, 40, 25)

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
            if event.key == pygame.K_w: vehicles[0] += 1
            if event.key == pygame.K_s and vehicles[0] > 0: vehicles[0] -= 1
            if event.key == pygame.K_d: vehicles[1] += 1
            if event.key == pygame.K_a and vehicles[1] > 0: vehicles[1] -= 1
            if event.key == pygame.K_i: vehicles[2] += 1
            if event.key == pygame.K_k and vehicles[2] > 0: vehicles[2] -= 1
            if event.key == pygame.K_l: vehicles[3] += 1
            if event.key == pygame.K_j and vehicles[3] > 0: vehicles[3] -= 1

            if event.key in [pygame.K_1,pygame.K_2,pygame.K_3,pygame.K_4]:
                emergency_road = event.key - pygame.K_1
                ambulance = spawn_ambulance(emergency_road)
                log_emergency(emergency_road)

            if event.key == pygame.K_ESCAPE:
                running = False

    if emergency_road is None:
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
    draw_cars()
    draw_vehicle_graph()

    if ambulance:
        move_ambulance()

    pygame.display.update()

pygame.quit()

