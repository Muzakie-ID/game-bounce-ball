"""Fisika bola: gerak dan tabrakan dengan tile (PRD §9.4). Milik Core & Physics."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.objects.tile import Tile


def move_and_collide(ball: "Ball", tiles: list["Tile"], dt: float) -> None:
    """Gerakkan bola sumbu X dulu lalu sumbu Y, dorong keluar dari tile yang ditabrak,
    dan atur ball.on_ground. Menabrak atap -> vy = 0."""
    raise NotImplementedError("Dikerjakan kelompok Core & Physics")
