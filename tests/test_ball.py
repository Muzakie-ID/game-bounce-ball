"""Test class Ball (PRD §9.3)."""
from game.config import JUMP_BOOST, JUMP_SPEED, MAX_FALL_SPEED, POWERUP_DURATION, RING_SCORE, START_LIVES
from game.core import Ball


def test_nilai_awal():
    """Bola baru punya nyawa START_LIVES dan skor 0."""
    ball = Ball(10, 20)
    assert ball.lives == START_LIVES
    assert ball.score == 0
    assert ball.spawn_point == (10, 20)
    assert not ball.is_dead


def test_lompat_hanya_di_lantai():
    """jump() tidak berefek kalau bola di udara."""
    ball = Ball(0, 0)
    ball.jump()
    assert ball.vy == 0
    ball.on_ground = True
    ball.jump()
    assert ball.vy == -JUMP_SPEED
    assert ball.pop_events() == ["jump"]


def test_lompat_dengan_boost():
    """Power-up jump membuat lompatan JUMP_BOOST kali lebih kuat."""
    ball = Ball(0, 0)
    ball.apply_powerup("jump")
    assert ball.jump_boost_timer == POWERUP_DURATION
    ball.on_ground = True
    ball.jump()
    assert ball.vy == -JUMP_SPEED * JUMP_BOOST


def test_gravitasi_dibatasi():
    """vy tidak boleh melebihi MAX_FALL_SPEED."""
    ball = Ball(0, 0)
    for _ in range(100):
        ball.update(0.05)
    assert ball.vy == MAX_FALL_SPEED


def test_take_damage_dan_respawn():
    """Kena damage: nyawa -1 dan kembali ke spawn_point."""
    ball = Ball(0, 0)
    ball.set_checkpoint(100, 50)
    ball.x = 500
    ball.take_damage()
    assert ball.lives == START_LIVES - 1
    assert (ball.x, ball.y) == (100, 50)
    assert "hurt" in ball.pop_events()


def test_mati_kalau_nyawa_habis():
    """is_dead True setelah nyawa habis."""
    ball = Ball(0, 0)
    for _ in range(START_LIVES):
        ball.take_damage()
    assert ball.is_dead


def test_ring_dan_powerup_life():
    """collect_ring menambah skor; power-up life menambah nyawa."""
    ball = Ball(0, 0)
    ball.collect_ring()
    ball.apply_powerup("life")
    assert ball.rings_collected == 1
    assert ball.score == RING_SCORE
    assert ball.lives == START_LIVES + 1


def test_reset_for_level_tidak_reset_nyawa_skor():
    """reset_for_level mempertahankan nyawa dan skor."""
    ball = Ball(0, 0)
    ball.collect_ring()
    ball.take_damage()
    ball.apply_powerup("jump")
    ball.reset_for_level((200, 100))
    assert ball.rings_collected == 0
    assert ball.jump_boost_timer == 0
    assert ball.spawn_point == (200, 100)
    assert ball.score == RING_SCORE
    assert ball.lives == START_LIVES - 1


def test_pop_events_mengosongkan():
    """pop_events mengembalikan kejadian lalu mengosongkan daftar."""
    ball = Ball(0, 0)
    ball.emit("ring")
    assert ball.pop_events() == ["ring"]
    assert ball.pop_events() == []
