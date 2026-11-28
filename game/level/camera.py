"""Class Camera untuk side-scrolling (PRD §9.6). Milik Level & Kamera."""
from __future__ import annotations

import pygame


class Camera:
    """Menggeser tampilan supaya bola tetap terlihat. Atribut: offset_x, offset_y."""

    def __init__(self, level_width: int, level_height: int) -> None:
        """Simpan ukuran level; offset_x = offset_y = 0."""
        raise NotImplementedError("Dikerjakan kelompok Level & Kamera")

    def update(self, target_rect: pygame.Rect) -> None:
        """Pusatkan target di layar, tapi jangan keluar dari tepi peta."""
        raise NotImplementedError("Dikerjakan kelompok Level & Kamera")

    def apply(self, rect: pygame.Rect) -> pygame.Rect:
        """Kembalikan rect baru yang sudah digeser offset (untuk digambar)."""
        raise NotImplementedError("Dikerjakan kelompok Level & Kamera")
