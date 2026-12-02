"""HUD (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.config import COLOR_TEXT

if TYPE_CHECKING:
    from game.core.ball import Ball

WARNA_PANEL = (0, 0, 0, 120)
TINGGI_PANEL = 40
JARAK_TEPI = 12


class HUD:
    """Menampilkan nyawa, skor, cincin, dan nomor level. Hanya membaca data bola."""

    def __init__(self) -> None:
        """Siapkan font."""
        self.font = pygame.font.Font(None, 32)

    def draw(self, surface, ball: "Ball", level_number: int, total_rings: int) -> None:
        """Gambar HUD di layar."""
        # Panel gelap transparan di bagian atas supaya tulisan mudah dibaca.
        panel = pygame.Surface((surface.get_width(), TINGGI_PANEL), pygame.SRCALPHA)
        panel.fill(WARNA_PANEL)
        surface.blit(panel, (0, 0))

        teks_list = [
            "Level " + str(level_number),
            "Nyawa " + str(ball.lives),
            "Skor " + str(ball.score),
            "Cincin " + str(ball.rings_collected) + "/" + str(total_rings),
        ]
        if ball.jump_boost_timer > 0:
            teks_list.append("Lompat tinggi " + str(round(ball.jump_boost_timer, 1)) + "s")

        # Tulis satu per satu dari kiri ke kanan.
        x = JARAK_TEPI
        for teks in teks_list:
            gambar = self.font.render(teks, True, COLOR_TEXT)
            posisi = gambar.get_rect(midleft=(x, TINGGI_PANEL // 2))
            surface.blit(gambar, posisi)
            x = posisi.right + JARAK_TEPI * 3
