"""Class Enemy dan FlyingEnemy (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_ENEMY, ENEMY_DISTANCE, ENEMY_SPEED
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Enemy(GameObject):
    """Musuh darat (simbol E): mondar-mandir horizontal sejauh `distance`."""

    color = COLOR_ENEMY
    image_name = "enemy"

    def __init__(self, x: float, y: float, distance: float = ENEMY_DISTANCE,
                 speed: float = ENEMY_SPEED) -> None:
        """Buat musuh di posisi (x, y)."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def update(self, dt: float) -> None:
        """Gerak kiri-kanan, berbalik setelah menempuh `distance` dari posisi awal."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """ball.take_damage()."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")


class FlyingEnemy(Enemy):
    """Musuh terbang (simbol F): mewarisi Enemy, tapi gerak naik-turun."""

    image_name = "flying_enemy"

    def update(self, dt: float) -> None:
        """Override: gerak naik-turun sejauh `distance`."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
