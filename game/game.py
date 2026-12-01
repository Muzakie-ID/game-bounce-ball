"""Class Game: game loop dan perpindahan state (PRD §9.8). Milik Core & Physics.

TAHAP 1 (selesai): window, game loop 60 FPS, bola.
TAHAP 2a (sekarang): peta asli dari Level, Camera, semua objek, dan pindah level.
TAHAP 2b (nanti, setelah Tim UI selesai): menu, pause, HUD, layar Game Over/Menang,
AudioManager, SaveManager, dan perpindahan state lengkap sesuai PRD §9.8.
Bagian yang masih sementara diberi tanda SEMENTARA.
"""
from __future__ import annotations

import pygame

from game.config import COLOR_BG, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TITLE
from game.core.ball import Ball
from game.core.physics import move_and_collide
from game.level import Camera, Level, get_level_files


class Game:
    """Mengatur seluruh game: membuka layar, menjalankan loop, memuat level, dan menggambar."""

    def __init__(self) -> None:
        """Nyalakan pygame, buat layar dan jam, lalu mulai permainan baru."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        # Daftar file peta: level_01.txt, level_02.txt, dst. (urut nama)
        self.level_files = get_level_files()
        self.level_index = 0
        self.level = None
        self.camera = None
        self.ball = None

        # SEMENTARA: menu belum ada, jadi game langsung masuk "playing".
        self.state = "playing"
        self.new_game()

    # ------------------------------------------------------------------
    # Mengatur level
    # ------------------------------------------------------------------
    def new_game(self) -> None:
        """Permainan baru (PRD §9.8): level pertama dan Ball baru (nyawa penuh, skor 0)."""
        self.load_level(0)
        start_x, start_y = self.level.ball_start
        self.ball = Ball(start_x, start_y)

    def load_level(self, index: int) -> None:
        """Muat level ke-`index` dari daftar file, lalu buat kamera seukuran peta."""
        self.level_index = index
        self.level = Level(self.level_files[index])
        self.camera = Camera(self.level.width, self.level.height)

    def next_level(self) -> None:
        """Pindah ke level berikutnya, atau menang kalau sudah level terakhir."""
        if self.level_index + 1 < len(self.level_files):
            self.load_level(self.level_index + 1)
            # Nyawa dan skor tetap; posisi, cincin, dan power-up direset (PRD §9.3).
            self.ball.reset_for_level(self.level.ball_start)
        else:
            # SEMENTARA: layar Menang belum ada, jadi langsung mulai permainan baru.
            self.new_game()

    # ------------------------------------------------------------------
    # Game loop
    # ------------------------------------------------------------------
    def run(self) -> None:
        """Jalankan loop utama sampai jendela ditutup."""
        while self.running:
            # dt = waktu sejak frame sebelumnya, dalam detik.
            # Dibatasi maksimal 3 frame supaya bola tidak menembus tile
            # kalau komputer sempat macet sebentar.
            dt = self.clock.tick(FPS) / 1000
            dt = min(dt, 3 / FPS)

            self.handle_events()
            if self.state == "playing":
                self.update(dt)
            self.draw()

        pygame.quit()

    def handle_events(self) -> None:
        """Langkah 1: tangani event dari pygame."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # SEMENTARA: Esc -> "paused" menunggu PauseMenu dari Tim UI.

    def update(self, dt: float) -> None:
        """Perbarui satu frame saat "playing", mengikuti urutan PRD §9.8."""
        ball = self.ball
        level = self.level

        # 2-4. Input, gravitasi, lalu gerak dan tabrakan dengan tile
        ball.handle_input(pygame.key.get_pressed())
        ball.update(dt)
        move_and_collide(ball, level.tiles, dt)

        # 5. Objek bergerak (musuh mondar-mandir, dst.)
        level.update(dt)

        # 6. Pintu keluar hanya berlaku selama bola sedang menyentuhnya
        ball.reached_exit = False

        # 7. Tabrakan dengan objek: setiap objek punya on_collide() sendiri (polimorfisme)
        for game_object in level.objects:
            if game_object.active and game_object.rect.colliderect(ball.rect):
                game_object.on_collide(ball)
                if ball.is_dead:
                    break

        # 8. Jatuh lewat lubang di dasar peta = kena damage (PRD §5)
        if ball.rect.top > level.height:
            ball.take_damage()

        # 9. SEMENTARA: AudioManager belum ada, jadi kejadian suara hanya dibuang.
        ball.pop_events()

        # 10. Kamera mengikuti bola
        self.camera.update(ball.rect)

        # 11. Kalah atau level selesai
        if ball.is_dead:
            # SEMENTARA: layar Game Over belum ada, jadi langsung mulai permainan baru.
            self.new_game()
        elif level.is_complete(ball):
            # SEMENTARA: suara "exit" diputar di sini setelah AudioManager ada.
            self.next_level()

    def draw(self) -> None:
        """Langkah 12: gambar latar, level, dan bola, lalu tampilkan ke layar."""
        self.screen.fill(COLOR_BG)
        self.level.draw(self.screen, self.camera)
        self.ball.draw(self.screen, self.camera)

        # SEMENTARA: HUD belum ada, jadi info ditampilkan di judul jendela.
        pygame.display.set_caption(
            f"{TITLE} | Level {self.level_index + 1}"
            f" | Nyawa {self.ball.lives}"
            f" | Skor {self.ball.score}"
            f" | Cincin {self.ball.rings_collected}/{self.level.total_rings}"
        )
        pygame.display.flip()
