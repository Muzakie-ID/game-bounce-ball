"""Class Spike (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_SPIKE
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Spike(GameObject):
    """Duri (simbol ^)."""

    color = COLOR_SPIKE
    image_name = "spike"

    def __init__(self, x: float, y: float) -> None:
        """Buat Spike di posisi (x, y)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """ball.take_damage()."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
