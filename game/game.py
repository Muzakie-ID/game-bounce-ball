"""Class Game: game loop dan perpindahan state (PRD §9.8). Milik Core & Physics.

TAHAP 1 (sekarang): window, game loop 60 FPS, bola, dan level uji sementara.
TAHAP 2 (integrasi, nanti): Level asli, Camera asli, menu, pause, HUD,
AudioManager, SaveManager, dan perpindahan state sesuai PRD §9.8.
"""
from __future__ import annotations

import pygame

from game.config import COLOR_BG, COLOR_TILE, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TILE_SIZE, TITLE
from game.core.ball import Ball
from game.core.game_object import GameObject
from game.core.physics import move_and_collide


class KameraSementara:
    """SEMENTARA: ganti dengan Camera asli dari game.level setelah kelompok Level selesai.

    Kamera ini tidak menggeser apa pun: rect digambar di posisi aslinya.
    """

    def apply(self, rect: pygame.Rect) -> pygame.Rect:
        """Kembalikan salinan rect tanpa digeser."""
        return rect.copy()


def buat_level_uji() -> list[GameObject]:
    """SEMENTARA: lantai, dinding, pijakan, dan atap untuk mencoba bola.

    Hapus setelah Level asli (game.level) tersedia.
    """
    tiles = []
    lantai_y = SCREEN_HEIGHT - TILE_SIZE
    jumlah_kolom = SCREEN_WIDTH // TILE_SIZE

    for kolom in range(jumlah_kolom):
        # Lubang di kolom 12 dan 13 untuk mencoba jatuh dan kehilangan nyawa.
        if kolom == 12 or kolom == 13:
            continue
        tiles.append(GameObject(kolom * TILE_SIZE, lantai_y))

    # Dinding kiri dan kanan setinggi 3 petak.
    for baris in range(1, 4):
        tiles.append(GameObject(0, lantai_y - baris * TILE_SIZE))
        tiles.append(GameObject((jumlah_kolom - 1) * TILE_SIZE, lantai_y - baris * TILE_SIZE))

    # Pijakan melayang dan satu balok atap untuk mencoba kepala terbentur.
    for kolom in range(5, 9):
        tiles.append(GameObject(kolom * TILE_SIZE, lantai_y - 3 * TILE_SIZE))
    tiles.append(GameObject(16 * TILE_SIZE, lantai_y - 3 * TILE_SIZE))

    for tile in tiles:
        tile.color = COLOR_TILE
    return tiles


class Game:
    """Mengatur seluruh game: membuka layar, menjalankan loop, dan menggambar."""

    def __init__(self) -> None:
        """Nyalakan pygame, buat layar, jam, bola, dan level uji sementara."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.start = (2 * TILE_SIZE, SCREEN_HEIGHT - 3 * TILE_SIZE)
        self.ball = Ball(self.start[0], self.start[1])
        self.tiles = buat_level_uji()  # SEMENTARA: ganti dengan Level(...).tiles
        self.camera = KameraSementara()  # SEMENTARA: ganti dengan Camera(...)

    def run(self) -> None:
        """Jalankan loop utama sampai jendela ditutup."""
        while self.running:
            # dt = waktu sejak frame sebelumnya, dalam detik.
            # Dibatasi maksimal 3 frame supaya bola tidak menembus tile
            # kalau komputer sempat macet sebentar.
            dt = self.clock.tick(FPS) / 1000
            dt = min(dt, 3 / FPS)

            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()

    def handle_events(self) -> None:
        """Tangani event dari pygame (sementara hanya tombol tutup jendela)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt: float) -> None:
        """Perbarui satu frame, mengikuti urutan PRD §9.8 yang sudah bisa dikerjakan."""
        self.ball.handle_input(pygame.key.get_pressed())
        self.ball.update(dt)
        move_and_collide(self.ball, self.tiles, dt)

        # Jatuh ke bawah layar = kena damage (PRD §5).
        if self.ball.rect.top > SCREEN_HEIGHT:
            self.ball.take_damage()

        # SEMENTARA: suara belum ada, jadi kejadian hanya dibuang.
        self.ball.pop_events()

        # SEMENTARA: menu Game Over belum ada, jadi langsung mulai ulang.
        if self.ball.is_dead:
            self.ball = Ball(self.start[0], self.start[1])

    def draw(self) -> None:
        """Gambar latar, tile, dan bola, lalu tampilkan ke layar."""
        self.screen.fill(COLOR_BG)
        for tile in self.tiles:
            tile.draw(self.screen, self.camera)
        self.ball.draw(self.screen, self.camera)
        pygame.display.flip()
