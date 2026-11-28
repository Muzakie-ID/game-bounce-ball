"""Class Ring (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_RING
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Ring(GameObject):
    """Cincin (simbol o)."""

    color = COLOR_RING
    image_name = "ring"

    def __init__(self, x: float, y: float) -> None:
        """Buat Ring di posisi (x, y)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """ball.collect_ring(), lalu self.active = False."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
