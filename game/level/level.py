"""Class Level dan get_level_files (PRD §9.6, §10). Milik Level & Kamera."""
from __future__ import annotations

import glob
import os
from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.level.camera import Camera


class Level:
    """Satu level: membaca peta .txt dan menyimpan semua objek.

    Atribut: tiles, objects, ball_start, total_rings, width, height.
    """

    def __init__(self, path: str) -> None:
        """Siapkan atribut lalu panggil self.load(path)."""
        raise NotImplementedError("Dikerjakan kelompok Level & Kamera")

    def load(self, path: str) -> None:
        """Baca file peta. Peta tidak valid -> ValueError dengan pesan jelas."""
        raise NotImplementedError("Dikerjakan kelompok Level & Kamera")

    def update(self, dt: float) -> None:
        """Update semua objek yang active."""
        for obj in self.objects:
            if obj.active:
                obj.update(dt)

    def draw(self, surface: pygame.Surface, camera: "Camera") -> None:
        """Gambar tiles lalu objects."""
        for tile in self.tiles:
            tile.draw(surface, camera)
        for obj in self.objects:
            obj.draw(surface, camera)

    def is_complete(self, ball: "Ball") -> bool:
        """True kalau ball.reached_exit dan ball.rings_collected >= self.total_rings."""
        return (
            ball.reached_exit
            and ball.rings_collected >= self.total_rings
        )


def get_level_files() -> list[str]:
    """Semua game/level/maps/level_*.txt, diurutkan nama."""
    maps_directory = os.path.join(os.path.dirname(__file__), "maps")
    pattern = os.path.join(maps_directory, "level_*.txt")
    return sorted(glob.glob(pattern))
