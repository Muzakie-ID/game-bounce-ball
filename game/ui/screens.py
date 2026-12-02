"""GameOverScreen dan WinScreen (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

import pygame

from game.config import COLOR_RING, COLOR_TEXT, SCREEN_HEIGHT, SCREEN_WIDTH

WARNA_GAME_OVER = (60, 0, 0)
WARNA_MENANG = (0, 70, 30)


def _tulis_tengah(surface, font, teks: str, warna, y: int) -> None:
    """Gambar teks rata tengah secara horizontal pada tinggi y."""
    gambar = font.render(teks, True, warna)
    posisi = gambar.get_rect(center=(SCREEN_WIDTH // 2, y))
    surface.blit(gambar, posisi)


class GameOverScreen:
    """Layar Game Over: Ulangi dan Ke Menu."""

    def __init__(self) -> None:
        """Siapkan daftar pilihan, indeks pilihan aktif, dan font."""
        self.pilihan = ["Ulangi", "Ke Menu"]
        self.hasil = ["retry", "menu"]
        self.indeks = 0
        self.font_judul = pygame.font.Font(None, 96)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_kecil = pygame.font.Font(None, 36)

    def handle_event(self, event) -> str | None:
        """Kembalikan "retry", "menu", atau None."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            self.indeks = (self.indeks - 1) % len(self.pilihan)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.indeks = (self.indeks + 1) % len(self.pilihan)
        elif event.key == pygame.K_RETURN:
            hasil = self.hasil[self.indeks]
            self.indeks = 0
            return hasil
        return None

    def draw(self, surface, score: int, high_score: int) -> None:
        """Gambar layar Game Over."""
        surface.fill(WARNA_GAME_OVER)
        _tulis_tengah(surface, self.font_judul, "Game Over", COLOR_TEXT, SCREEN_HEIGHT // 5)
        _tulis_tengah(surface, self.font_kecil, "Skor: " + str(score), COLOR_TEXT, SCREEN_HEIGHT // 3 + 10)
        _tulis_tengah(
            surface, self.font_kecil, "High score: " + str(high_score),
            COLOR_TEXT, SCREEN_HEIGHT // 3 + 50,
        )
        for i, nama in enumerate(self.pilihan):
            if i == self.indeks:
                _tulis_tengah(surface, self.font_menu, "> " + nama, COLOR_RING, SCREEN_HEIGHT // 2 + 60 + i * 60)
            else:
                _tulis_tengah(surface, self.font_menu, nama, COLOR_TEXT, SCREEN_HEIGHT // 2 + 60 + i * 60)


class WinScreen:
    """Layar Menang."""

    def __init__(self) -> None:
        """Siapkan font."""
        self.font_judul = pygame.font.Font(None, 96)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_kecil = pygame.font.Font(None, 36)

    def handle_event(self, event) -> str | None:
        """Kembalikan "menu" atau None."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            return "menu"
        return None

    def draw(self, surface, score: int, high_score: int, new_record: bool) -> None:
        """Gambar layar Menang; tampilkan "Rekor baru!" kalau new_record."""
        surface.fill(WARNA_MENANG)
        _tulis_tengah(surface, self.font_judul, "Kamu Menang!", COLOR_TEXT, SCREEN_HEIGHT // 5)
        _tulis_tengah(surface, self.font_kecil, "Skor: " + str(score), COLOR_TEXT, SCREEN_HEIGHT // 3 + 10)
        _tulis_tengah(
            surface, self.font_kecil, "High score: " + str(high_score),
            COLOR_TEXT, SCREEN_HEIGHT // 3 + 50,
        )
        if new_record:
            _tulis_tengah(surface, self.font_menu, "Rekor baru!", COLOR_RING, SCREEN_HEIGHT // 2 + 40)
        _tulis_tengah(
            surface, self.font_kecil, "Tekan Enter untuk ke menu",
            COLOR_TEXT, SCREEN_HEIGHT - 60,
        )
