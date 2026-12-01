WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

# Paramètres physiques de la voiture
CAR_ACCELERATION = 0.05

# Limite de vitesse en marche avant et arrière
CAR_MAX_SPEED = 6
CAR_MAX_REVERSE_SPEED = 2

# Frottement de l'air : la vitesse diminue progressivement
CAR_AIR_FRICTION = 0.991

# Dimensions de la voiture
CAR_WIDTH = 30
CAR_HEIGHT = 50

# Vitesse de rotation de la voiture (degrés par frame)
CAR_TURN_SPEED = 2

# Adhérence de la voiture (entre 0 et 1)
CAR_GRIP = 0.06

# Paramètres physiques selon le terrain
# Paramètres physiques selon le terrain (valeurs de test)
TERRAIN_PHYSICS = {
    "road": {
        "friction": 0.993,
        "grip": 0.06
    },

    "grass": {
        "friction": 0.965,
        "grip": 0.5
    },

    "dirt": {
        "friction": 0.955,
        "grip": 0.15
    },

    "ice": {
        "friction": 0.999,
        "grip": 0.01
    }
}


class GameState:
    MENU = "menu"
    RACING = "racing"
    PAUSED = "paused"
    CIRCUIT_SELECT = "circuit_select"


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
