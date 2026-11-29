---
applyTo: "game/level/**"
---

<!-- File ini dibuat dari game/level/AGENTS.md. Kalau aturan berubah, ubah game/level/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Level & Kamera

Folder ini milik **Kelompok 4b · Level & Kamera (4 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/04b-level-kamera.md`.

## Cakupan

Kamu **hanya boleh** mengubah `game/level/` (`level.py`, `camera.py`, `__init__.py`, dan `maps/`).

## Yang kamu buat (salinan ringkas PRD §9.6 dan §10)

Kalau ada perbedaan, **PRD yang menang**.

```python
# level.py
class Level:
    def __init__(self, path: str) -> None
        # self.tiles, self.objects, self.ball_start, self.total_rings, self.width, self.height
    def load(self, path: str) -> None          # peta tidak valid -> ValueError dengan pesan jelas
    def update(self, dt: float) -> None        # update objek yang active
    def draw(self, surface, camera) -> None    # gambar tiles, lalu objects
    def is_complete(self, ball) -> bool        # ball.reached_exit and ball.rings_collected >= total_rings

def get_level_files() -> list[str]             # game/level/maps/level_*.txt, urut nama

# camera.py
class Camera:
    def __init__(self, level_width: int, level_height: int) -> None   # offset_x, offset_y
    def update(self, target_rect) -> None      # pusatkan target, jangan keluar tepi peta
    def apply(self, rect) -> pygame.Rect       # rect baru yang sudah digeser offset
```

Simbol peta: `#` Tile · `.`/spasi kosong · `B` bola · `o` Ring · `^` Spike · `C` Checkpoint · `E` Enemy · `F` FlyingEnemy · `J` PowerUp("jump") · `L` PowerUp("life") · `X` ExitDoor.

Posisi piksel = `kolom * TILE_SIZE`, `baris * TILE_SIZE`.

## Aturan validasi peta (wajib dicek di `load()`)

- Semua baris sama panjang.
- Tepi kiri dan kanan berupa `#`.
- Baris paling bawah hanya berisi `#` atau kosong (`.`/spasi). Petak kosong di baris ini adalah lubang tempat bola bisa jatuh.
- Tepat satu `B`, tepat satu `X`, minimal satu `o`.
- Simbol tidak dikenal -> `ValueError` yang menyebut baris dan kolomnya.

## Catatan teknis

- `Level` membuat objek dengan class dari `game.objects` (milik kelompok Objek). Kalau class-nya belum selesai, kerangka dari Koordinator sudah cukup untuk dipanggil, karena konstruktornya sudah sesuai kontrak.
- `get_level_files()` memakai `glob`/`os` dari Python standar, dengan path relatif terhadap folder file ini (pakai `os.path.dirname(__file__)`), supaya tetap jalan dari folder mana pun.
- Desain level: mudah di awal, makin sulit. Setiap level harus **bisa ditamatkan** dengan lompatan normal (lebar celah dan tinggi pijakan sesuai `JUMP_SPEED` dan `GRAVITY`).

## Jangan

- Jangan mengubah class objek atau `Ball`. Kalau perlu, tulis draf Issue untuk kelompok pemiliknya.
- Jangan menambah simbol peta baru tanpa persetujuan Koordinator.
- Jangan mengatur perpindahan level di `game.py`; itu milik Core. Kamu cukup menyediakan `is_complete()` dan `get_level_files()`.

## Selesai kalau

`level_01.txt` sampai `level_05.txt` valid dan bisa ditamatkan, `Level` memuat semua simbol dengan benar, kamera mengikuti bola tanpa keluar tepi peta, dan `pytest` lulus.
