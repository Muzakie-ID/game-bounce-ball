"""SaveManager (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

import json
import os

from game.config import SAVE_FILE


class SaveManager:
    """Membaca dan menulis save.json (high score)."""

    def __init__(self, path: str = SAVE_FILE) -> None:
        """Simpan path file save."""
        self.path = path

    def load(self) -> dict:
        """File tidak ada/rusak -> {"high_score": 0}."""
        data_awal = {"high_score": 0}
        if not os.path.exists(self.path):
            return data_awal

        try:
            with open(self.path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, ValueError):
            # ValueError juga menangkap json.JSONDecodeError (isi file rusak).
            return data_awal

        # Isi file harus berupa dict dengan high_score bilangan bulat.
        if not isinstance(data, dict) or not isinstance(data.get("high_score"), int):
            return data_awal
        return data

    def save(self, data: dict) -> None:
        """Tulis data ke file."""
        try:
            with open(self.path, "w", encoding="utf-8") as file:
                json.dump(data, file)
        except OSError:
            # Gagal menyimpan (misalnya folder tidak bisa ditulis): game tetap jalan.
            pass

    def get_high_score(self) -> int:
        """Kembalikan high score."""
        return self.load()["high_score"]

    def update_high_score(self, score: int) -> bool:
        """True kalau rekor baru (dan langsung disimpan)."""
        data = self.load()
        if score > data["high_score"]:
            data["high_score"] = score
            self.save(data)
            return True
        return False
