"""MainMenu dan PauseMenu (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

import pygame

from game.config import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    COLOR_TEXT,
    COLOR_BG,
    COLOR_RING,
)

WARNA_LAPISAN = (0, 0, 0, 160)


def _tulis_tengah(surface, font, teks: str, warna, y: int) -> None:
    """Gambar teks rata tengah secara horizontal pada tinggi y."""
    gambar = font.render(teks, True, warna)
    posisi = gambar.get_rect(center=(SCREEN_WIDTH // 2, y))
    surface.blit(gambar, posisi)


def _gambar_pilihan(surface, font, daftar: list, indeks: int, y_awal: int) -> None:
    """Gambar daftar pilihan. Pilihan aktif berwarna COLOR_RING dan diberi tanda '> '."""
    for i, nama in enumerate(daftar):
        if i == indeks:
            teks = "> " + nama
            warna = COLOR_RING
        else:
            teks = nama
            warna = COLOR_TEXT
        _tulis_tengah(surface, font, teks, warna, y_awal + i * 60)


class MainMenu:
    """Menu utama: Mulai dan Keluar, menampilkan high score."""

    def __init__(self) -> None:
        """Siapkan daftar pilihan, indeks pilihan aktif, dan font."""
        self.pilihan = ["Mulai", "Keluar"]
        self.hasil = ["start", "quit"]
        self.indeks = 0
        self.font_judul = pygame.font.Font(None, 96)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_kecil = pygame.font.Font(None, 32)

    def handle_event(self, event) -> str | None:
        """Kembalikan "start", "quit", atau None."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            self.indeks = (self.indeks - 1) % len(self.pilihan)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.indeks = (self.indeks + 1) % len(self.pilihan)
        elif event.key == pygame.K_RETURN:
            return self.hasil[self.indeks]
        return None

    def draw(self, surface, high_score: int) -> None:
        """Gambar menu utama: judul, pilihan, dan high score."""
        surface.fill(COLOR_BG)
        _tulis_tengah(surface, self.font_judul, "Bounce Ball", COLOR_TEXT, SCREEN_HEIGHT // 5)
        _gambar_pilihan(surface, self.font_menu, self.pilihan, self.indeks, SCREEN_HEIGHT // 2)
        _tulis_tengah(
            surface, self.font_kecil, "High score: " + str(high_score),
            COLOR_TEXT, SCREEN_HEIGHT - 60,
        )


class PauseMenu:
    """Menu pause: Lanjut dan Ke Menu."""

    def __init__(self) -> None:
        """Siapkan daftar pilihan, indeks pilihan aktif, dan font."""
        self.pilihan = ["Lanjut", "Ke Menu"]
        self.hasil = ["resume", "menu"]
        self.indeks = 0
        self.font_judul = pygame.font.Font(None, 80)
        self.font_menu = pygame.font.Font(None, 48)

    def handle_event(self, event) -> str | None:
        """Kembalikan "resume", "menu", atau None. Tombol Esc langsung "resume"."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key == pygame.K_ESCAPE:
            self.indeks = 0
            return "resume"
        if event.key in (pygame.K_UP, pygame.K_w):
            self.indeks = (self.indeks - 1) % len(self.pilihan)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.indeks = (self.indeks + 1) % len(self.pilihan)
        elif event.key == pygame.K_RETURN:
            hasil = self.hasil[self.indeks]
            self.indeks = 0
            return hasil
        return None

    def draw(self, surface) -> None:
        """Gambar lapisan gelap transparan di atas level, lalu tulisan dan pilihan."""
        lapisan = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        lapisan.fill(WARNA_LAPISAN)
        surface.blit(lapisan, (0, 0))

        _tulis_tengah(surface, self.font_judul, "Pause", COLOR_TEXT, SCREEN_HEIGHT // 3)
        _gambar_pilihan(surface, self.font_menu, self.pilihan, self.indeks, SCREEN_HEIGHT // 2)