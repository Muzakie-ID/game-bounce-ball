"""Class GameObject, induk semua objek game (PRD §9.2). Milik Core & Physics."""
from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.config import TILE_SIZE

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.level.camera import Camera


class GameObject:
    """Induk semua objek di dalam game."""

    color: tuple[int, int, int] = (255, 255, 255)  # warna cadangan kalau gambar tidak ada
    image_name: str | None = None  # nama gambar di assets/images, None = pakai warna

    def __init__(self, x: float, y: float, w: int = TILE_SIZE, h: int = TILE_SIZE) -> None:
        """Siapkan self.rect, self.image (hasil load_image), dan self.active = True."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def update(self, dt: float) -> None:
        """Perbarui objek setiap frame. Default: tidak melakukan apa-apa."""

    def draw(self, surface: pygame.Surface, camera: "Camera") -> None:
        """Gambar self.image (atau kotak self.color) di camera.apply(self.rect), hanya kalau active."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def on_collide(self, ball: "Ball") -> None:
        """Efek saat bersentuhan dengan bola. Default: tidak melakukan apa-apa."""
