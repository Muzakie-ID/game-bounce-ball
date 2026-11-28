"""Test awal dari Koordinator: semua modul kontrak bisa di-import.

Kelompok QA boleh menambah test lain di file terpisah.
"""


def test_semua_modul_bisa_diimport():
    """Kerangka PRD §7 dan §9 lengkap sehingga semua kelompok bisa import."""
    import game.config  # noqa: F401
    import game.game  # noqa: F401
    from game.core import Ball, GameObject, load_image, load_sound, move_and_collide  # noqa: F401
    from game.objects import (  # noqa: F401
        Checkpoint, Enemy, ExitDoor, FlyingEnemy, PowerUp, Ring, Spike, Tile,
    )
    from game.level import Camera, Level, get_level_files  # noqa: F401
    from game.ui import (  # noqa: F401
        HUD, AudioManager, GameOverScreen, MainMenu, PauseMenu, SaveManager, WinScreen,
    )


def test_pewarisan_sesuai_kontrak():
    """Semua objek turunan GameObject; FlyingEnemy turunan Enemy (PRD §2, §9.5)."""
    from game.core import Ball, GameObject
    from game.objects import (
        Checkpoint, Enemy, ExitDoor, FlyingEnemy, PowerUp, Ring, Spike, Tile,
    )

    for cls in (Ball, Tile, Spike, Ring, Checkpoint, Enemy, PowerUp, ExitDoor):
        assert issubclass(cls, GameObject)
    assert issubclass(FlyingEnemy, Enemy)
