"""Class Game: game loop dan perpindahan state (PRD §9.8). Milik Core & Physics.

State: "menu", "playing", "paused", "game_over", "win".
Game berisi Level, Camera, HUD, menu, AudioManager, dan SaveManager (komposisi).
"""
from __future__ import annotations

import pygame

from game.config import COLOR_BG, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TITLE
from game.core.assets import load_image
from game.core.ball import Ball
from game.core.physics import move_and_collide
from game.level import Camera, Level, get_level_files
from game.ui import (
    HUD,
    AudioManager,
    GameOverScreen,
    MainMenu,
    PauseMenu,
    SaveManager,
    WinScreen,
)


class Game:
    """Mengatur seluruh game: layar, loop utama, state, level, UI, suara, dan high score."""

    def __init__(self) -> None:
        """Init pygame, layar, jam, semua UI, AudioManager, SaveManager."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        # Gambar latar (opsional). Kalau tidak ada, pakai warna COLOR_BG.
        self.background = load_image("background", (SCREEN_WIDTH, SCREEN_HEIGHT))

        # Bagian UI, suara, dan penyimpanan
        self.main_menu = MainMenu()
        self.pause_menu = PauseMenu()
        self.hud = HUD()
        self.game_over_screen = GameOverScreen()
        self.win_screen = WinScreen()
        self.audio = AudioManager()
        self.save = SaveManager()
        self.new_record = False
        self.high_score = self.save.get_high_score()  # disimpan supaya file tidak dibaca tiap frame

        # Daftar file peta: level_01.txt, level_02.txt, dst. (urut nama)
        self.level_files = get_level_files()
        self.level_index = 0
        self.level = None
        self.camera = None
        self.ball = None

        self.state = "menu"

    # ------------------------------------------------------------------
    # Mengatur level
    # ------------------------------------------------------------------
    def new_game(self) -> None:
        """Permainan baru (PRD §9.8): level pertama dan Ball baru (nyawa penuh, skor 0)."""
        self.load_level(0)
        start_x, start_y = self.level.ball_start
        self.ball = Ball(start_x, start_y)
        self.camera.update(self.ball.rect)
        self.new_record = False
        self.state = "playing"
        self.audio.play_music()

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
            self.camera.update(self.ball.rect)
        else:
            self.end_game("win")

    def end_game(self, new_state: str) -> None:
        """Masuk "game_over" atau "win": simpan high score, hentikan musik, putar suara."""
        self.new_record = self.save.update_high_score(self.ball.score)
        self.high_score = self.save.get_high_score()
        self.audio.stop_music()
        self.audio.play_sound(new_state)  # nama file suara: game_over / win
        self.state = new_state

    # ------------------------------------------------------------------
    # Game loop
    # ------------------------------------------------------------------
    def run(self) -> None:
        """Jalankan loop utama sampai keluar."""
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
        """Langkah 1: tangani event, lalu pindah state sesuai tabel PRD §9.8."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if self.state == "menu":
                result = self.main_menu.handle_event(event)
                if result == "start":
                    self.new_game()
                elif result == "quit":
                    self.running = False

            elif self.state == "playing":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.state = "paused"

            elif self.state == "paused":
                result = self.pause_menu.handle_event(event)
                if result == "resume":
                    self.state = "playing"
                elif result == "menu":
                    self.audio.stop_music()
                    self.state = "menu"

            elif self.state == "game_over":
                result = self.game_over_screen.handle_event(event)
                if result == "retry":
                    self.new_game()
                elif result == "menu":
                    self.state = "menu"

            elif self.state == "win":
                result = self.win_screen.handle_event(event)
                if result == "menu":
                    self.state = "menu"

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

        # 9. Putar suara untuk setiap kejadian dari bola
        for name in ball.pop_events():
            self.audio.play_sound(name)

        # 10. Kamera mengikuti bola
        self.camera.update(ball.rect)

        # 11. Kalah atau level selesai
        if ball.is_dead:
            self.end_game("game_over")
        elif level.is_complete(ball):
            self.audio.play_sound("exit")
            self.next_level()

    def draw_world(self) -> None:
        """Gambar latar, level, bola, dan HUD."""
        if self.background is not None:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(COLOR_BG)
        self.level.draw(self.screen, self.camera)
        self.ball.draw(self.screen, self.camera)
        self.hud.draw(self.screen, self.ball, self.level_index + 1, self.level.total_rings)

    def draw(self) -> None:
        """Langkah 12: gambar sesuai state, lalu tampilkan ke layar."""
        if self.state == "menu":
            self.main_menu.draw(self.screen, self.high_score)
        elif self.state == "playing":
            self.draw_world()
        elif self.state == "paused":
            self.draw_world()
            self.pause_menu.draw(self.screen)
        elif self.state == "game_over":
            self.game_over_screen.draw(self.screen, self.ball.score, self.high_score)
        elif self.state == "win":
            self.win_screen.draw(
                self.screen, self.ball.score, self.high_score, self.new_record
            )
        pygame.display.flip()
