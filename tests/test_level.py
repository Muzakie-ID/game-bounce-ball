"""Test Level, get_level_files, dan Camera (PRD §9.6, §10)."""
import pytest

from game.config import SCREEN_WIDTH, TILE_SIZE
from game.core import Ball
from game.level import Camera, Level, get_level_files
from game.objects import ExitDoor, Ring

PETA_CONTOH = [
    "##########",
    "#........#",
    "#.B.o..X.#",
    "##########",
]


def tulis_peta(tmp_path, baris):
    """Tulis peta ke file sementara dan kembalikan path-nya."""
    path = tmp_path / "level_test.txt"
    path.write_text("\n".join(baris) + "\n", encoding="utf-8")
    return str(path)


def test_minimal_lima_level_dan_semua_valid():
    """Ada minimal 5 file level dan semuanya bisa dimuat."""
    files = get_level_files()
    assert len(files) >= 5
    for path in files:
        Level(path)


def test_memuat_peta(tmp_path):
    """Atribut Level terisi benar dari peta."""
    level = Level(tulis_peta(tmp_path, PETA_CONTOH))
    assert level.ball_start == (2 * TILE_SIZE, 2 * TILE_SIZE)
    assert level.total_rings == 1
    assert level.width == 10 * TILE_SIZE
    assert level.height == 4 * TILE_SIZE
    assert any(isinstance(obj, Ring) for obj in level.objects)
    assert any(isinstance(obj, ExitDoor) for obj in level.objects)


@pytest.mark.parametrize("baris", [
    ["##########", "#.B.o..X#", "##########"],     # panjang beda
    ["##########", "#.B.o....#", "##########"],    # tanpa X
    ["##########", "#.BBo..X.#", "##########"],    # B dua
    ["##########", "#.B....X.#", "##########"],    # tanpa ring
    ["##########", "..B.o..X.#", "##########"],    # tepi kiri bukan #
    ["##########", "#.B.o..X.#", "####^#####"],    # baris bawah berisi duri
    ["##########", "#.B.o..Z.#", "##########"],    # simbol tidak dikenal
])
def test_peta_tidak_valid(tmp_path, baris):
    """Peta tidak valid -> ValueError."""
    with pytest.raises(ValueError):
        Level(tulis_peta(tmp_path, baris))


def test_is_complete_butuh_semua_ring(tmp_path):
    """Level selesai hanya kalau di pintu dan semua cincin diambil."""
    level = Level(tulis_peta(tmp_path, PETA_CONTOH))
    ball = Ball(0, 0)
    ball.reached_exit = True
    assert not level.is_complete(ball)
    ball.collect_ring()
    assert level.is_complete(ball)
    ball.reached_exit = False
    assert not level.is_complete(ball)


def test_kamera_tidak_keluar_peta():
    """Offset kamera dibatasi di tepi peta."""
    camera = Camera(SCREEN_WIDTH * 2, 500)
    camera.update(Ball(0, 0).rect)
    assert camera.offset_x == 0
    camera.update(Ball(SCREEN_WIDTH * 2, 0).rect)
    assert camera.offset_x == SCREEN_WIDTH
    ball = Ball(SCREEN_WIDTH, 0)
    camera.update(ball.rect)
    assert camera.apply(ball.rect).centerx == SCREEN_WIDTH // 2
