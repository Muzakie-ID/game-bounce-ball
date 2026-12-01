"""Fisika bola: gerak dan tabrakan dengan tile (PRD §9.4). Milik Core & Physics.

Kenapa sumbu X dan Y dipisah? Kalau bola bergerak miring dan menabrak sudut,
kita tidak tahu harus didorong ke samping atau ke atas. Dengan menggerakkan
X dulu lalu Y, setiap tabrakan jelas arahnya.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.objects.tile import Tile


def move_and_collide(ball: "Ball", tiles: list["Tile"], dt: float) -> None:
    """Gerakkan bola sumbu X dulu lalu sumbu Y, dorong keluar dari tile yang ditabrak,
    dan atur ball.on_ground. Menabrak atap -> vy = 0."""
    # 1. Sumbu X (kiri-kanan)
    ball.x = ball.x + ball.vx * dt
    ball.rect.x = round(ball.x)
    for tile in tiles:
        if ball.rect.colliderect(tile.rect):
            if ball.vx > 0:
                ball.rect.right = tile.rect.left  # menabrak dinding di kanan
            elif ball.vx < 0:
                ball.rect.left = tile.rect.right  # menabrak dinding di kiri
            ball.x = ball.rect.x

    # 2. Sumbu Y (atas-bawah)
    ball.on_ground = False
    ball.y = ball.y + ball.vy * dt
    ball.rect.y = round(ball.y)
    for tile in tiles:
        if ball.rect.colliderect(tile.rect):
            if ball.vy > 0:
                ball.rect.bottom = tile.rect.top  # mendarat di lantai
                ball.vy = 0
                ball.on_ground = True
            elif ball.vy < 0:
                ball.rect.top = tile.rect.bottom  # kepala menabrak atap
                ball.vy = 0
            ball.y = ball.rect.y

    # 3. Cek kaki: saat diam di lantai, gerakan per frame bisa kurang dari 1 piksel
    #    sehingga rect tidak sempat menyentuh tile. Kita cek 1 piksel di bawah bola.
    if not ball.on_ground and ball.vy >= 0:
        feet = ball.rect.move(0, 1)
        for tile in tiles:
            if feet.colliderect(tile.rect):
                ball.on_ground = True
                break
