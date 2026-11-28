"""Class Tile (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_TILE
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Tile(GameObject):
    """Lantai/dinding (simbol #). Tabrakannya ditangani move_and_collide."""

    color = COLOR_TILE
    image_name = "tile"

    def __init__(self, x: float, y: float) -> None:
        """Buat Tile di posisi (x, y)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """Tidak melakukan apa-apa."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
