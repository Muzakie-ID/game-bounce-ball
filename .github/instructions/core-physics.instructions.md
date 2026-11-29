---
applyTo: "game/core/**,game/config.py,game/game.py"
---

<!-- File ini dibuat dari game/core/AGENTS.md. Kalau aturan berubah, ubah game/core/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Core & Physics

Folder ini milik **Kelompok 3 · Core & Physics (4 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/03-core-physics.md`.

## Cakupan

Kamu **boleh** mengubah:
- `game/core/` (`assets.py`, `game_object.py`, `ball.py`, `physics.py`, `__init__.py`)
- `game/config.py`
- `game/game.py`

Kamu **tidak boleh** mengubah folder lain. Kode Core adalah **fondasi**: semua kelompok bergantung padanya, jadi kontraknya harus dijaga paling ketat.

## Kontrak yang kamu implementasikan (salinan ringkas PRD §9.1–9.4, §9.8)

Kalau ada perbedaan, **PRD yang menang**.

```python
# assets.py
def load_image(name: str, size: tuple[int, int]) -> pygame.Surface | None   # file tidak ada -> None
def load_sound(name: str) -> pygame.mixer.Sound | None                     # tidak ada / mixer mati -> None

# game_object.py
class GameObject:
    color: tuple[int, int, int]; image_name: str | None      # atribut class
    def __init__(self, x: float, y: float, w: int = TILE_SIZE, h: int = TILE_SIZE) -> None
        # self.rect, self.image, self.active = True
    def update(self, dt: float) -> None
    def draw(self, surface, camera) -> None        # pakai camera.apply(self.rect); skip kalau tidak active
    def on_collide(self, ball) -> None

# ball.py
class Ball(GameObject):
    # x, y, vx, vy, on_ground, lives, score, rings_collected,
    # spawn_point, reached_exit, jump_boost_timer
    is_dead (property), handle_input(keys), jump(), update(dt), take_damage(), respawn(),
    set_checkpoint(x, y), collect_ring(), add_score(points), add_life(),
    apply_powerup(kind), reset_for_level(start), emit(event_name), pop_events()

# physics.py
def move_and_collide(ball, tiles, dt) -> None     # sumbu X dulu, lalu Y; atur on_ground

# game.py
class Game:
    def __init__(self) -> None
    def run(self) -> None
```

Nama kejadian untuk `emit()`: `"jump"`, `"hurt"`, `"ring"`, `"checkpoint"`, `"powerup"`. Suara `exit` tidak lewat `emit()`: `Game` memutarnya saat level selesai.

## Catatan teknis

- `load_image()` hanya memanggil `convert_alpha()` kalau layar sudah dibuat (`pygame.display.get_surface()` tidak `None`), supaya test tanpa layar tidak error.
- `Ball` menyimpan posisi presisi di `self.x` dan `self.y` (float), lalu menyalinnya ke `self.rect` setiap kali berubah.
- `move_and_collide()` hanya membaca `tile.rect`. Jangan import class `Tile` di sini kecuali untuk type hint (`from __future__ import annotations` atau string).
- Selama kelompok Objek dan Level belum selesai, `Game` boleh memakai **level uji sementara** (misalnya lantai buatan sendiri dari `GameObject`) di dalam `game.py`. Hapus setelah `Level` asli tersedia.
- Urutan frame dan perpindahan state di `Game` harus mengikuti PRD §9.8, termasuk langkah 6 (`ball.reached_exit = False` setiap frame) dan "Ulangi" = permainan baru dari level 1. Suara `exit`, `game_over`, `win` dan musik diputar `Game` sesuai tabel suara di PRD §9.8; Esc saat pause = Lanjut.

## Jangan

- Jangan membuat class objek (Spike, Ring, dll.), `Level`, `Camera`, atau UI. Itu milik kelompok lain.
- Jangan mengubah nilai di `config.py` yang sudah disepakati tanpa memberi tahu semua kelompok lewat Koordinator.
- Jangan menambah parameter wajib baru ke method kontrak.

## Selesai kalau

`python main.py` menampilkan bola yang bisa bergerak dan melompat di lantai, tabrakan dengan tile benar (tidak tembus, tidak menempel di dinding), dan `pytest` lulus.
