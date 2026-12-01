"""Class Camera untuk side-scrolling (PRD §9.6). Milik Level & Kamera."""
from __future__ import annotations

import pygame

from game.config import SCREEN_HEIGHT, SCREEN_WIDTH


class Camera:
    """Menggeser tampilan supaya bola tetap terlihat. Atribut: offset_x, offset_y."""

    def __init__(self, level_width: int, level_height: int) -> None:
        """Simpan ukuran level; offset_x = offset_y = 0."""
        self.level_width = level_width
        self.level_height = level_height
        self.offset_x: float = 0
        self.offset_y: float = 0

    def update(self, target_rect: pygame.Rect) -> None:
        """Pusatkan target di layar, tapi jangan keluar dari tepi peta."""
        if self.level_width <= SCREEN_WIDTH:
            self.offset_x = 0
        else:
            self.offset_x = max(
                0,
                min(
                    target_rect.centerx - SCREEN_WIDTH / 2,
                    self.level_width - SCREEN_WIDTH,
                ),
            )

        if self.level_height <= SCREEN_HEIGHT:
            self.offset_y = 0
        else:
            self.offset_y = max(
                0,
                min(
                    target_rect.centery - SCREEN_HEIGHT / 2,
                    self.level_height - SCREEN_HEIGHT,
                ),
            )

    def apply(self, rect: pygame.Rect) -> pygame.Rect:
        """Kembalikan rect baru yang sudah digeser offset (untuk digambar)."""
        return rect.move(-self.offset_x, -self.offset_y)
