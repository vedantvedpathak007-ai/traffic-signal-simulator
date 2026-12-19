import pygame
import time
from datetime import datetime

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Photo-Realistic Traffic Simulator")
clock = pygame.time.Clock()

# ---------------- LOAD IMAGES ----------------
def load_img(path, size):
    return pygame.transform.scale(
        pygame.image.load(path).convert_alpha(), size
    )

road_img = load_img("assets/road.png", (1000, 800))
car_blue = load_img("assets/car_blue.png", (30, 50))
ambulance_img = load_img("assets/ambulance.png", (35, 80))

signal_imgs = {
    "RED": load_img("assets/signal_red.png", (40, 120)),
    "YELLOW": load_img("assets/signal_yellow.png", (40, 120)),
    "GREEN": load_img("assets/signal_green.png", (40, 120)),
}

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

emergency_road = None
ambulance_pos = None

# ---------------- LOGGING ----------------
def log_emergency(road):
    with open("emergency_log.txt", "a") as f:
        f.write(f"{datetime.now()} - Emergency on {roads[road]}\n")

# ---------------- DRAW ----------------
def draw_background():
    screen.blit(road_img, (0, 0))

def draw_signals():
    positions = [(300,200),(620,200),(620,520),(300,520)]
    for i in range(4):
        state = "RED"
        if emergency_road == i:
            state = "GREEN"
        elif i == current_green:
            state = signal_state
        screen.blit(signal_imgs[state], positions[i])

def draw_vehicle_counts():
    pos = [(360,20),(800,360),(360,740),(20,360)]
    for i in range(4):
        txt = font.render(f"{roads[i]}: {vehicles[i]}", True, (0,0,0))
        screen.blit(txt, pos[i])

def draw_cars():
    # North → South (left lane)
    for c in range(min(vehicles[0], 4)):
        screen.blit(car_blue, (365, 80 + c*60))

    # South → North
    for c in range(min(vehicles[2], 4)):
        screen.blit(car_blue, (415, 650 - c*60))

    # West → East
    for c in range(min(vehicles[3], 4)):
        screen.blit(car_blue, (80 + c*60, 365))

    # East → West
    for c in range(min(vehicles[1], 4)):
        screen.blit(car_blue, (700 - c*60, 415))

# ---------------- AMBULANCE ----------------
def spawn_ambulance(road):
    if road == 0: return [365, 0]
    if road == 1: return [1000, 415]
    if road == 2: return [415, 800]
    if road == 3: return [0, 365]

def move_ambulance():
    global ambulance_pos, emergency_road
    if emergency_road == 0: ambulance_pos[1] += 6
    if emergency_road == 1: ambulance_pos[0] -= 6
    if emergency_road == 2: ambulance_pos[1] -= 6
    if emergency_road == 3: ambulance_pos[0] += 6

    screen.blit(ambulance_img, ambulance_pos)

    if not (0 <= ambulance_pos[0] <= WIDTH and 0 <= ambulance_pos[1] <= HEIGHT):
        ambulance_pos = None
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
    draw_background()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_1,pygame.K_2,pygame.K_3,pygame.K_4]:
                emergency_road = event.key - pygame.K_1
                ambulance_pos = spawn_ambulance(emergency_road)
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

    if ambulance_pos:
        move_ambulance()

    pygame.display.update()

pygame.quit()
