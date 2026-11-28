"""Pengaturan pytest bersama: pygame tanpa layar dan tanpa suara."""
import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
import pytest


@pytest.fixture(autouse=True, scope="session")
def pygame_init():
    """Nyalakan pygame sekali untuk semua test."""
    pygame.init()
    yield
    pygame.quit()
