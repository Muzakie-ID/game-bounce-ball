"""Class Checkpoint (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_CHECKPOINT
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Checkpoint(GameObject):
    """Checkpoint (simbol C). Atribut: activated: bool = False."""

    color = COLOR_CHECKPOINT
    image_name = "checkpoint"

    def __init__(self, x: float, y: float) -> None:
        """Buat Checkpoint di posisi (x, y) dengan status belum aktif."""
        # Panggil konstruktor induk (GameObject) supaya rect, image, dan active siap.
        super().__init__(x, y)
        # Penanda apakah checkpoint sudah pernah disentuh bola.
        self.activated = False

    def on_collide(self, ball: "Ball") -> None:
        """Kalau belum aktif: ball.set_checkpoint(self.rect.x, self.rect.y), self.activated = True, gambar jadi checkpoint_active."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
