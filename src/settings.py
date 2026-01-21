WIDTH, HEIGHT = 1280, 720
FPS = 60

BG_COLOR = (15, 10, 20)
WALL_COLOR = (60, 50, 70)
DOOR_COLOR = (100, 80, 60)

TILE_SIZE = 64  # размер клетки карты в пикселях

# --- PLAYER ---
PLAYER_SPEED = 260  # px/s
PLAYER_SIZE = (26, 18)

# --- BULLETS ---
BULLET_COLOR = (255, 255, 0)

# --- ENEMIES (Новое!) ---
ENEMY_SPEED = 200
ENEMY_VISION_RADIUS = 400
ENEMY_FOV = 90  # Угол обзора в градусах (конус)

# --- WEAPONS ---
WEAPONS_DATA = {
    "pistol": {
        "cooldown": 400,       # мс между выстрелами
        "speed": 900,          # скорость пули
        "damage": 100,
        "spread": 2,           # разброс в градусах
        "image_color": (100, 100, 100) # Серый
    },
    "bat": {
        "cooldown": 500,
        "speed": 0,
        "damage": 100,
        "image_color": (139, 69, 19)
    }
}
# ... старые настройки ...

# Слои отрисовки (чем выше число, тем позже рисуется)
LAYER_FLOOR = 0
LAYER_BLOOD = 1
LAYER_ITEMS = 2
LAYER_WALLS = 3
LAYER_ACTORS = 4 # Игрок и враги
LAYER_BULLETS = 5

# Настройки крови
BLOOD_COLOR = (200, 0, 0) # Темно-красный
BLOOD_NUM_PARTICLES = 10 # Сколько пятен от одного трупа

