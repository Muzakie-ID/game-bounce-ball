"""Class Game: game loop dan perpindahan state (PRD §9.8). Milik Core & Physics."""
from __future__ import annotations


class Game:
    """Mengatur seluruh game: state "menu", "playing", "paused", "game_over", "win"."""

    def __init__(self) -> None:
        """Nyalakan pygame, buat layar, jam, semua UI, AudioManager, dan SaveManager."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def run(self) -> None:
        """Jalankan loop utama sampai pemain keluar."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")
