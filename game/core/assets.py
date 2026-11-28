"""Pemuat gambar dan suara (PRD §9.1). Milik Core & Physics."""
from __future__ import annotations

import pygame


def load_image(name: str, size: tuple[int, int]) -> pygame.Surface | None:
    """Muat assets/images/<name>.png dan ubah ukurannya ke `size`.

    Kembalikan None kalau file tidak ada (TIDAK boleh error).
    """
    raise NotImplementedError("Dikerjakan kelompok Core & Physics")


def load_sound(name: str) -> pygame.mixer.Sound | None:
    """Muat assets/sounds/<name>.wav.

    Kembalikan None kalau tidak ada atau kalau mixer tidak aktif (TIDAK boleh error).
    """
    raise NotImplementedError("Dikerjakan kelompok Core & Physics")
