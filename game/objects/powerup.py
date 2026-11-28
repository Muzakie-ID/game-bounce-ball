"""Class PowerUp (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_POWERUP
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class PowerUp(GameObject):
    """Power-up (simbol J = "jump", L = "life"). Atribut: kind."""

    color = COLOR_POWERUP
    image_name = None  # diisi di __init__: "powerup_jump" atau "powerup_life" sesuai kind

    def __init__(self, x: float, y: float, kind: str) -> None:
        """Buat PowerUp di posisi (x, y)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """ball.apply_powerup(self.kind), lalu self.active = False."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
