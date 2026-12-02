"""AudioManager (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

import os

import pygame

from game.config import ASSET_DIR
from game.core.assets import PROJECT_DIR, load_sound


class AudioManager:
    """Memutar efek suara dan musik. File hilang tidak boleh membuat error."""

    def __init__(self, enabled: bool = True) -> None:
        """Siapkan mixer dan tempat menyimpan suara."""
        self.enabled = enabled
        self.sounds: dict[str, pygame.mixer.Sound | None] = {}

        if self.enabled and pygame.mixer.get_init() is None:
            try:
                pygame.mixer.init()
            except pygame.error:
                self.enabled = False

    def play_sound(self, name: str) -> None:
        """Putar suara; kalau tidak ada, diam saja (TIDAK error)."""
        if not self.enabled:
            return

        if name not in self.sounds:
            self.sounds[name] = load_sound(name)

        sound = self.sounds[name]
        if sound is not None:
            try:
                sound.play()
            except pygame.error:
                pass

    def play_music(self, name: str = "music", loop: bool = True) -> None:
        """Putar musik latar."""
        if not self.enabled or pygame.mixer.get_init() is None:
            return

        path = os.path.join(PROJECT_DIR, ASSET_DIR, "sounds", name + ".ogg")
        if not os.path.exists(path):
            return

        try:
            pygame.mixer.music.load(path)
            if loop:
                pygame.mixer.music.play(-1)
            else:
                pygame.mixer.music.play()
        except pygame.error:
            pass

    def stop_music(self) -> None:
        """Hentikan musik latar."""
        if not self.enabled or pygame.mixer.get_init() is None:
            return

        try:
            pygame.mixer.music.stop()
        except pygame.error:
            pass
