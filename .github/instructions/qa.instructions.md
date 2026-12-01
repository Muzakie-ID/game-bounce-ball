---
applyTo: "tests/**"
---

<!-- File ini dibuat dari tests/AGENTS.md. Kalau aturan berubah, ubah tests/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Tests (QA)

Folder ini milik **Kelompok 6 · QA & Testing (5 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/06-qa.md`.

## Cakupan

Kamu **hanya boleh** mengubah `tests/` (`conftest.py`, `TEST_CASES.md`, `test_*.py`).

**Kamu tidak memperbaiki bug di kode game.** Tugas QA adalah menemukan, membuktikan, dan melaporkan bug. Perbaikan dilakukan kelompok pemilik kode.

## Setup test tanpa layar

`tests/conftest.py` wajib berisi pengaturan ini sebelum pygame dipakai:

```python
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
```

## Yang diuji

Test ditulis berdasarkan **kontrak di PRD §9**, bukan berdasarkan isi kode saat ini. Kalau kode tidak sesuai kontrak, itu bug.

| File | Menguji |
|---|---|
| `test_ball.py` | `jump()` hanya saat `on_ground`, gravitasi, `take_damage()`, `respawn()`, `collect_ring()`, `apply_powerup()`, `reset_for_level()`, `pop_events()` |
| `test_physics.py` | `move_and_collide()`: mendarat di lantai, tidak tembus dinding, kepala menabrak atap |
| `test_objects.py` | `on_collide()` setiap objek; `Enemy` berbalik arah; `Ring` jadi tidak active |
| `test_level.py` | Memuat peta valid; `ValueError` untuk peta rusak; `total_rings`; `is_complete()`; `get_level_files()`; semua peta di `maps/` valid |
| `test_camera.py` | `apply()` menggeser rect; `update()` tidak keluar tepi peta |
| `test_save_manager.py` | File tidak ada / rusak; rekor baru vs bukan rekor (pakai `tmp_path`) |

## Aturan

- Satu test menguji satu hal. Nama test menjelaskan perilaku, misalnya `test_ball_cannot_jump_in_air`.
- Untuk peta uji, tulis file sementara di `tmp_path`, jangan bergantung pada isi `level_01.txt`.
- Pakai **bola tiruan** kalau menguji objek sebelum `Ball` selesai.
- Test yang gagal karena bug **jangan diubah supaya lulus**. Buat Issue, lalu tandai sementara dengan `@pytest.mark.xfail(reason="Issue #<nomor>")`.
- Jangan menambah library selain `pytest`.

## Laporan bug

Pakai template `.github/ISSUE_TEMPLATE/bug_report.md`. Wajib ada: langkah mereproduksi, hasil yang diharapkan, hasil sebenarnya, label kelompok, dan prioritas (PRD §14).
