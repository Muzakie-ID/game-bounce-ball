"""Class Ball, bola pemain (PRD §9.3). Milik Core & Physics."""
from __future__ import annotations

from game.config import COLOR_BALL
from game.core.game_object import GameObject


class Ball(GameObject):
    """Bola yang dikendalikan pemain.

    Atribut: x, y, vx, vy, on_ground, lives, score, rings_collected,
    spawn_point, reached_exit, jump_boost_timer.
    """

    color = COLOR_BALL
    image_name = "ball"

    def __init__(self, x: float, y: float) -> None:
        """Siapkan semua atribut bola sesuai kontrak PRD §9.3."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    @property
    def is_dead(self) -> bool:
        """True kalau lives <= 0."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def handle_input(self, keys) -> None:
        """Baca keys = pygame.key.get_pressed(); atur vx dan panggil jump()."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def jump(self) -> None:
        """Lompat hanya kalau on_ground; kena boost kalau timer > 0; emit("jump")."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def update(self, dt: float) -> None:
        """Tambah gravitasi ke vy (maks MAX_FALL_SPEED) dan kurangi jump_boost_timer."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def take_damage(self) -> None:
        """lives -= 1; kalau masih hidup -> respawn(); emit("hurt")."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def respawn(self) -> None:
        """Pindah ke spawn_point, vx = vy = 0."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def set_checkpoint(self, x: float, y: float) -> None:
        """Ubah spawn_point; emit("checkpoint")."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def collect_ring(self) -> None:
        """rings_collected += 1; add_score(RING_SCORE); emit("ring")."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def add_score(self, points: int) -> None:
        """Tambah skor sebanyak points."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def add_life(self) -> None:
        """lives += 1."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def apply_powerup(self, kind: str) -> None:
        """"jump" -> jump_boost_timer = POWERUP_DURATION; "life" -> add_life(); emit("powerup")."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def reset_for_level(self, start: tuple[float, float]) -> None:
        """Siapkan bola untuk level baru. Nyawa dan skor TIDAK direset."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def emit(self, event_name: str) -> None:
        """Simpan nama kejadian (untuk suara)."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")

    def pop_events(self) -> list[str]:
        """Kembalikan semua kejadian lalu kosongkan daftarnya."""
        raise NotImplementedError("Dikerjakan kelompok Core & Physics")
