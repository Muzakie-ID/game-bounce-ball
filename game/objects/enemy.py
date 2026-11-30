"""Class Enemy dan FlyingEnemy (PRD §9.5). Milik Objek & Rintangan."""
from __future__ import annotations

from typing import TYPE_CHECKING

from game.config import COLOR_ENEMY, ENEMY_DISTANCE, ENEMY_SPEED
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


class Enemy(GameObject):
    """Musuh darat (simbol E): mondar-mandir horizontal sejauh `distance`."""

    color = COLOR_ENEMY
    image_name = "enemy"

    def __init__(self, x: float, y: float, distance: float = ENEMY_DISTANCE,
                 speed: float = ENEMY_SPEED) -> None:
        """Buat musuh di posisi (x, y).

        distance: jarak maksimal dari posisi awal sebelum berbalik (piksel).
        speed: kecepatan gerak (piksel per detik).
        """
        # Panggil konstruktor induk (GameObject) supaya rect, image, dan active siap.
        super().__init__(x, y)
        self.distance = distance
        self.speed = speed
        # Posisi awal: titik balik musuh saat kembali.
        self.start_x = float(x)
        self.start_y = float(y)
        # Posisi presisi (float). rect hanya bisa menyimpan bilangan bulat,
        # jadi gerakan kecil per frame disimpan di sini lalu disalin ke rect.
        self.pos_x = float(x)
        self.pos_y = float(y)
        # Arah gerak: 1 = menjauhi posisi awal (Enemy ke kanan, FlyingEnemy ke atas),
        # -1 = kembali ke posisi awal.
        self.direction = 1

    def update(self, dt: float) -> None:
        """Gerak kiri-kanan, berbalik setelah menempuh `distance` dari posisi awal."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")

    def on_collide(self, ball: "Ball") -> None:
        """ball.take_damage()."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")


class FlyingEnemy(Enemy):
    """Musuh terbang (simbol F): mewarisi Enemy, tapi gerak naik-turun."""

    image_name = "flying_enemy"

    def update(self, dt: float) -> None:
        """Override: gerak naik-turun sejauh `distance`."""
        raise NotImplementedError("Dikerjakan kelompok Objek & Rintangan")
