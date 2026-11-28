"""MainMenu dan PauseMenu (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations


class MainMenu:
    """Menu utama: Mulai dan Keluar, menampilkan high score."""

    def handle_event(self, event) -> str | None:
        """Kembalikan "start", "quit", atau None."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def draw(self, surface, high_score: int) -> None:
        """Gambar menu utama."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")


class PauseMenu:
    """Menu pause: Lanjut dan Ke Menu."""

    def handle_event(self, event) -> str | None:
        """Kembalikan "resume", "menu", atau None."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def draw(self, surface) -> None:
        """Gambar menu pause."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")
