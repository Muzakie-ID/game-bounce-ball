"""Class ExitDoor (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_EXIT
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class ExitDoor(GameObject):
    """Pintu keluar (simbol X)."""

    color = COLOR_EXIT
    image_name = "exit"

    def __init__(self, x: float, y: float) -> None:
        """Buat ExitDoor di posisi (x, y)."""
        # Panggil konstruktor induk (GameObject) supaya rect, image, dan active siap.
        super().__init__(x, y)

    def on_collide(self, ball: "Ball") -> None:
        """ball.reached_exit = True (tanpa emit; Game mereset nilainya setiap frame)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
