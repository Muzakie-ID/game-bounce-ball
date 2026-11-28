"""HUD (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.core.ball import Ball


class HUD:
    """Menampilkan nyawa, skor, cincin, dan nomor level. Hanya membaca data bola."""

    def draw(self, surface, ball: "Ball", level_number: int, total_rings: int) -> None:
        """Gambar HUD di layar."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")
