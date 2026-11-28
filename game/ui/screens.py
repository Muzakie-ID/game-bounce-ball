"""GameOverScreen dan WinScreen (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations


class GameOverScreen:
    """Layar Game Over: Ulangi dan Ke Menu."""

    def handle_event(self, event) -> str | None:
        """Kembalikan "retry", "menu", atau None."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def draw(self, surface, score: int, high_score: int) -> None:
        """Gambar layar Game Over."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")


class WinScreen:
    """Layar Menang."""

    def handle_event(self, event) -> str | None:
        """Kembalikan "menu" atau None."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def draw(self, surface, score: int, high_score: int, new_record: bool) -> None:
        """Gambar layar Menang; tampilkan "Rekor baru!" kalau new_record."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")
