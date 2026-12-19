# TrafficSignalSimulator
A simple **pygame**‑based traffic‑signal simulator for a four‑way intersection.

## 📖 Overview
- Simulates a4‑way intersection (North, East, South, West)- Traffic‑light timing adapts: **green time = BASE_GREEN + vehicles×FACTOR**.- Vehicles are represented by simple blue rectangles; they disappear when the light turns green.\n- Press **1‑4** to trigger an emergency on a chosen road – an orange ambulance appears, logs the event, and ends when it leaves the window.\n- Keyboard controls to increase/decrease vehicle counts per direction.\n- Simple rendering of roads, traffic lights, cars, and an info panel (vehicle counts + current signal).

## 📦 Requirements
- Python3.8+- `pygame` library (`pip install pygame`)

## 🛠️ Installation
```bash
git clone https://github.com/vedantvedpathak007-ai/traffic-signal-simulator.git
cd traffic-signal-simulator
pip install pygame
```

## 🚀 How to Run
```bash
python main.py
```

The simulation opens a window titled **“Traffic Signal Simulator”**.

### Controls
| Key | Action |
|-----|--------|
| **W** | Increase North‑bound vehicle count |
| **S** | Decrease North‑bound vehicle count |
| **D** | Increase East‑bound vehicle count |
| **A** | Decrease East‑bound vehicle count |
| **I** | Increase South‑bound vehicle count |
| **K** | Decrease South‑bound vehicle count |
| **L** | Increase West‑bound vehicle count |
| **J** | Decrease West‑bound vehicle count |
| **1‑4** | Set an emergency road (1=North,2=East,3=South,4=West). An ambulance spawns and logs the event. |
| **Esc** | Quit the simulation |

### Controls
| Key | Action |
|-----|--------|
| **W** | Increase North‑bound vehicle count |
| **S** | Decrease North‑bound vehicle count |
| **D** | Increase East‑bound vehicle count |
| **A** | Decrease East‑bound vehicle count |
| **I** | Increase South‑bound vehicle count |
| **K** | Decrease South‑bound vehicle count |
| **L** | Increase West‑bound vehicle count |
| **J** | Decrease West‑bound vehicle count |
| **1‑4** | Set an emergency road (1=North,2=East,3=South,4=West). An ambulance spawns and logs the event. |
| **Esc** | Quit the simulation |

### Controls (repeated for clarity)
| Key | Action |
|-----|--------|
| **W** | Increase North‑bound vehicle count |
| **S** | Decrease North‑bound vehicle count |
| **D** | Increase East‑bound vehicle count |
| **A** | Decrease East‑bound vehicle count |
| **I** | Increase South‑bound vehicle count |
| **K** | Decrease South‑bound vehicle count |
| **L** | Increase West‑bound vehicle count |
| **J** | Decrease West‑bound vehicle count |
| **1‑4** | Set an emergency road (1=North,2=East,3=South,4=West). An ambulance spawns and logs the event. |
| **Esc** | Quit the simulation |

### What the Simulation Does
1. **Green phase** lasts `BASE_GREEN + vehicles[road] * FACTOR` seconds.  \n2. After green, the light turns **yellow** for `YELLOW_TIME` seconds, then switches to the next green direction.  \n3. Vehicles waiting on a red light stay on‑screen; they move only when their road is green.  \n4. When an ambulance is active, that road stays green for the whole duration of the emergency.

### Controls (repeated for clarity)
| Key | Action |
|-----|--------|
| **W** | Increase North‑bound vehicle count |
| **S** | Decrease North‑bound vehicle count |
| **D** | Increase East‑bound vehicle count |
| **A** | Decrease East‑bound vehicle count |
| **I** | Increase South‑bound vehicle count |
| **K** | Decrease South‑bound vehicle count |
| **L** | Increase West‑bound vehicle count |
| **J** | Decrease West‑bound vehicle count |
| **1‑4** | Set an emergency road (1=North,2=East,3=South,4=West). An ambulance spawns and logs the event. |
| **Esc** | Quit the simulation |

### What the Simulation Does
1. **Green phase** lasts `BASE_GREEN + vehicles[road] * FACTOR` seconds.  \n2. After green, the light turns **yellow** for `YELLOW_TIME` seconds, then switches to the next green direction.  \n3. Vehicles waiting on a red light stay on‑screen; they move only when their road is green.  \n4. When an ambulance is active, that road stays green for the whole duration of the emergency.