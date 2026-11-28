"""AudioManager (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations


class AudioManager:
    """Memutar efek suara dan musik. File hilang tidak boleh membuat error."""

    def __init__(self, enabled: bool = True) -> None:
        """Siapkan mixer dan tempat menyimpan suara."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def play_sound(self, name: str) -> None:
        """Putar suara; kalau tidak ada, diam saja (TIDAK error)."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def play_music(self, name: str = "music", loop: bool = True) -> None:
        """Putar musik latar."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")

    def stop_music(self) -> None:
        """Hentikan musik latar."""
        raise NotImplementedError("Dikerjakan kelompok UI, Audio & Save")
