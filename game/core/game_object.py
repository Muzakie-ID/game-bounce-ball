"""Class GameObject, induk semua objek game (PRD §9.2). Milik Core & Physics."""
from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.config import TILE_SIZE
from game.core.assets import load_image

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.level.camera import Camera


class GameObject:
    """Induk semua objek di dalam game.

    Setiap turunan cukup mengisi atribut class `color` dan `image_name`,
    lalu meng-override method yang perilakunya berbeda (misalnya on_collide).
    """

    color: tuple[int, int, int] = (255, 255, 255)  # warna cadangan kalau gambar tidak ada
    image_name: str | None = None  # nama gambar di assets/images, None = pakai warna

    def __init__(self, x: float, y: float, w: int = TILE_SIZE, h: int = TILE_SIZE) -> None:
        """Siapkan posisi dan ukuran (rect), gambar, dan status aktif."""
        self.rect = pygame.Rect(round(x), round(y), w, h)
        self.image = load_image(self.image_name, (w, h))
        self.active = True

    def update(self, dt: float) -> None:
        """Perbarui objek setiap frame. Default: tidak melakukan apa-apa."""

    def draw(self, surface: pygame.Surface, camera: "Camera") -> None:
        """Gambar self.image (atau kotak self.color) di camera.apply(self.rect), hanya kalau active."""
        if not self.active:
            return

        screen_rect = camera.apply(self.rect)
        if self.image is not None:
            surface.blit(self.image, screen_rect)
        else:
            pygame.draw.rect(surface, self.color, screen_rect)

    def on_collide(self, ball: "Ball") -> None:
        """Efek saat bersentuhan dengan bola. Default: tidak melakukan apa-apa."""
