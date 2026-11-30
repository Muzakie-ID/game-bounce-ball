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
        # Geser posisi presisi: kecepatan x waktu x arah (1 = kanan, -1 = kiri).
        self.pos_x += self.direction * self.speed * dt

        # Jarak dari posisi awal. Nilainya 0 sampai `distance`.
        jarak = self.pos_x - self.start_x
        if jarak >= self.distance:
            # Sudah sampai ujung kanan: tahan di ujung, lalu berbalik ke kiri.
            self.pos_x = self.start_x + self.distance
            self.direction = -1
        elif jarak <= 0:
            # Sudah kembali ke posisi awal: tahan di situ, lalu berbalik ke kanan.
            self.pos_x = self.start_x
            self.direction = 1

        # Salin posisi presisi ke rect supaya musuh tergambar di tempat yang benar.
        self.rect.x = round(self.pos_x)

    def on_collide(self, ball: "Ball") -> None:
        """Bola yang menyentuh musuh kehilangan satu nyawa."""
        ball.take_damage()


class FlyingEnemy(Enemy):
    """Musuh terbang (simbol F): mewarisi Enemy, tapi gerak naik-turun."""

    image_name = "flying_enemy"

    def update(self, dt: float) -> None:
        """Override: gerak naik-turun sejauh `distance`."""
        # Di layar, sumbu y membesar ke BAWAH. Jadi bergerak ke atas = y dikurangi.
        # direction 1 = naik (menjauhi posisi awal), -1 = turun (kembali).
        self.pos_y -= self.direction * self.speed * dt

        # Jarak naik dari posisi awal. Nilainya 0 sampai `distance`.
        jarak = self.start_y - self.pos_y
        if jarak >= self.distance:
            # Sudah setinggi `distance`: tahan di puncak, lalu turun.
            self.pos_y = self.start_y - self.distance
            self.direction = -1
        elif jarak <= 0:
            # Sudah kembali ke posisi awal: tahan di situ, lalu naik lagi.
            self.pos_y = self.start_y
            self.direction = 1

        self.rect.y = round(self.pos_y)
