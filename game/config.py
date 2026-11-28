"""Konstanta bersama game Bounce Ball (PRD §8).

Semua angka penting diambil dari sini. Dilarang menulis angka ini langsung di file lain.
"""

# Layar
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
FPS = 60
TITLE = "Bounce Ball"

# Ukuran satu petak peta (piksel)
TILE_SIZE = 48

# Fisika (satuan: piksel per detik, dt dalam detik)
GRAVITY = 1800
MOVE_SPEED = 240
JUMP_SPEED = 720
MAX_FALL_SPEED = 900
JUMP_BOOST = 1.4
POWERUP_DURATION = 5.0

# Musuh
ENEMY_SPEED = 80
ENEMY_DISTANCE = TILE_SIZE * 3

# Aturan
START_LIVES = 3
RING_SCORE = 100

# Path
ASSET_DIR = "assets"
SAVE_FILE = "save.json"

# Warna cadangan (dipakai kalau gambar belum ada)
COLOR_BG = (135, 206, 235)
COLOR_BALL = (220, 30, 30)
COLOR_TILE = (139, 69, 19)
COLOR_SPIKE = (120, 120, 120)
COLOR_RING = (255, 215, 0)
COLOR_CHECKPOINT = (0, 150, 255)
COLOR_ENEMY = (90, 0, 140)
COLOR_POWERUP = (0, 200, 0)
COLOR_EXIT = (30, 30, 30)
COLOR_TEXT = (255, 255, 255)
