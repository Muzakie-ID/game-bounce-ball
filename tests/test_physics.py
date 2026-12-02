"""Test move_and_collide (PRD §9.4)."""
from game.config import TILE_SIZE
from game.core import Ball, move_and_collide
from game.objects import Tile


def test_mendarat_di_lantai():
    """Bola yang jatuh berhenti di atas tile dan on_ground True."""
    tile = Tile(0, TILE_SIZE * 2)
    ball = Ball(0, TILE_SIZE * 2 - TILE_SIZE - 5)
    ball.vy = 600
    move_and_collide(ball, [tile], 0.1)
    assert ball.rect.bottom == tile.rect.top
    assert ball.on_ground
    assert ball.vy == 0


def test_menabrak_dinding_kanan():
    """Bola yang bergerak ke kanan didorong keluar dari dinding."""
    wall = Tile(TILE_SIZE * 2, 0)
    ball = Ball(TILE_SIZE - 5, 0)
    ball.vx = 240
    move_and_collide(ball, [wall], 0.1)
    assert ball.rect.right == wall.rect.left


def test_menabrak_atap():
    """Bola yang naik menabrak atap: vy = 0."""
    roof = Tile(0, 0)
    ball = Ball(0, TILE_SIZE + 5)
    ball.vy = -600
    move_and_collide(ball, [roof], 0.1)
    assert ball.rect.top == roof.rect.bottom
    assert ball.vy == 0


def test_di_udara_tidak_on_ground():
    """Tanpa tile, bola tidak menyentuh lantai."""
    ball = Ball(0, 0)
    ball.vy = 100
    move_and_collide(ball, [], 0.1)
    assert not ball.on_ground
