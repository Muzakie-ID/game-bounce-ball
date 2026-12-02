"""Test menu dan layar UI (PRD §9.7)."""
import pygame

from game.config import SCREEN_HEIGHT, SCREEN_WIDTH
from game.core import Ball
from game.ui import HUD, AudioManager, GameOverScreen, MainMenu, PauseMenu, WinScreen


def tekan(key):
    """Buat event tombol ditekan."""
    return pygame.event.Event(pygame.KEYDOWN, key=key)


def test_main_menu():
    """Enter = start; turun lalu Enter = quit."""
    menu = MainMenu()
    assert menu.handle_event(tekan(pygame.K_RETURN)) == "start"
    menu.handle_event(tekan(pygame.K_DOWN))
    assert menu.handle_event(tekan(pygame.K_RETURN)) == "quit"


def test_pause_menu():
    """Esc = resume; turun lalu Enter = menu."""
    menu = PauseMenu()
    assert menu.handle_event(tekan(pygame.K_ESCAPE)) == "resume"
    menu.handle_event(tekan(pygame.K_DOWN))
    assert menu.handle_event(tekan(pygame.K_RETURN)) == "menu"


def test_game_over_screen():
    """Enter = retry; turun lalu Enter = menu."""
    screen = GameOverScreen()
    assert screen.handle_event(tekan(pygame.K_RETURN)) == "retry"
    screen.handle_event(tekan(pygame.K_DOWN))
    assert screen.handle_event(tekan(pygame.K_RETURN)) == "menu"


def test_win_screen():
    """Enter = menu; tombol lain None."""
    screen = WinScreen()
    assert screen.handle_event(tekan(pygame.K_a)) is None
    assert screen.handle_event(tekan(pygame.K_RETURN)) == "menu"


def test_semua_draw_tidak_error():
    """Semua method draw bisa dipanggil tanpa error dan HUD tidak mengubah bola."""
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    ball = Ball(0, 0)
    MainMenu().draw(surface, 100)
    PauseMenu().draw(surface)
    HUD().draw(surface, ball, 1, 3)
    GameOverScreen().draw(surface, 50, 100)
    WinScreen().draw(surface, 200, 200, True)
    assert ball.lives == 3 and ball.score == 0


def test_audio_suara_tidak_ada():
    """Suara yang tidak ada tidak membuat error."""
    audio = AudioManager()
    audio.play_sound("tidak_ada")
    audio.play_music("tidak_ada")
    audio.stop_music()
