"""Pemuat gambar dan suara (PRD §9.1). Milik Core & Physics.

Semua aset bersifat opsional: kalau file belum ada, fungsi di sini
mengembalikan None dan game tetap jalan dengan warna cadangan.
"""
from __future__ import annotations

import os

import pygame

from game.config import ASSET_DIR

# Folder utama proyek (dua tingkat di atas file ini: game/core/ -> game/ -> proyek).
# Dipakai supaya aset tetap ketemu walaupun game dijalankan dari folder lain.
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load_image(name: str, size: tuple[int, int]) -> pygame.Surface | None:
    """Muat assets/images/<name>.png dan ubah ukurannya ke `size`.

    Kembalikan None kalau file tidak ada (TIDAK boleh error).
    """
    if name is None:
        return None

    path = os.path.join(PROJECT_DIR, ASSET_DIR, "images", name + ".png")
    if not os.path.exists(path):
        return None

    try:
        image = pygame.image.load(path)
    except pygame.error:
        # File ada tapi rusak: anggap saja tidak ada.
        return None

    image = pygame.transform.scale(image, size)

    # convert_alpha() butuh layar yang sudah dibuat. Saat pytest berjalan
    # tanpa layar, langkah ini dilewati supaya tidak error.
    if pygame.display.get_surface() is not None:
        image = image.convert_alpha()
    return image


def load_sound(name: str) -> pygame.mixer.Sound | None:
    """Muat assets/sounds/<name>.wav.

    Kembalikan None kalau tidak ada atau kalau mixer tidak aktif (TIDAK boleh error).
    """
    if pygame.mixer.get_init() is None:
        return None

    path = os.path.join(PROJECT_DIR, ASSET_DIR, "sounds", name + ".wav")
    if not os.path.exists(path):
        return None

    try:
        return pygame.mixer.Sound(path)
    except pygame.error:
        return None
