"""SaveManager (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

from game.config import SAVE_FILE


class SaveManager:
    """Membaca dan menulis save.json (high score)."""

    def __init__(self, path: str = SAVE_FILE) -> None:
        """Simpan path file save."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def load(self) -> dict:
        """File tidak ada/rusak -> {"high_score": 0}."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def save(self, data: dict) -> None:
        """Tulis data ke file."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def get_high_score(self) -> int:
        """Kembalikan high score."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def update_high_score(self, score: int) -> bool:
        """True kalau rekor baru (dan langsung disimpan)."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")
