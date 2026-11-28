---
applyTo: "game/objects/**"
---

<!-- File ini dibuat dari game/objects/AGENTS.md. Kalau aturan berubah, ubah game/objects/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Objek & Rintangan

Folder ini milik **Kelompok 4a · Objek & Rintangan (4 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/04a-objek.md`.

## Cakupan

Kamu **hanya boleh** mengubah `game/objects/`. Jangan mengubah `game/core/`, `game/level/`, `game/ui/`, atau `tests/`.

## Yang kamu buat (salinan ringkas PRD §9.5)

Semua class **turunan `GameObject`** dari `game.core.game_object`. Kalau ada perbedaan, **PRD yang menang**.

| Class | File | `on_collide(ball)` |
|---|---|---|
| `Tile(x, y)` | `tile.py` | tidak melakukan apa-apa |
| `Spike(x, y)` | `spike.py` | `ball.take_damage()` |
| `Ring(x, y)` | `ring.py` | `ball.collect_ring()`, lalu `self.active = False` |
| `Checkpoint(x, y)` | `checkpoint.py` | kalau `not self.activated`: `ball.set_checkpoint(self.rect.x, self.rect.y)`, `self.activated = True`, ganti gambar ke `checkpoint_active` |
| `Enemy(x, y, distance=ENEMY_DISTANCE, speed=ENEMY_SPEED)` | `enemy.py` | `ball.take_damage()` |
| `FlyingEnemy(Enemy)` | `enemy.py` | warisan dari `Enemy`; override `update()` jadi naik-turun |
| `PowerUp(x, y, kind)` | `powerup.py` | `ball.apply_powerup(self.kind)`, lalu `self.active = False` |
| `ExitDoor(x, y)` | `exit_door.py` | `ball.reached_exit = True` (tanpa `emit()`; `Game` mereset nilainya setiap frame) |

Setiap class mengisi atribut class `color` (dari `config.py`) dan `image_name` (lihat PRD §11).

`game/objects/__init__.py` harus meng-export semua class di atas.

## Ini inti penilaian OOP

- **Inheritance:** semua turunan `GameObject`; `FlyingEnemy` turunan `Enemy`.
- **Polymorphism:** setiap class punya `on_collide()` sendiri, dan `Game` memanggil semuanya dengan cara yang sama.
- **Encapsulation:** ubah bola **hanya lewat method `Ball`**. Jangan menulis `ball.lives -= 1` atau `ball.score += 100` langsung. Satu-satunya pengecualian di kontrak adalah `ball.reached_exit = True` di `ExitDoor`.

Pakai `super().__init__(...)` di setiap konstruktor.

## Catatan teknis

- `Enemy` mengingat posisi awal, bergerak `speed * dt` per frame, dan berbalik arah setelah menempuh `distance` dari posisi awal.
- `on_collide()` dipanggil `Game`, bukan oleh objek sendiri. Objek tidak perlu mencari bola.
- Kalau `Ball` dari Core belum selesai, uji objekmu dengan **bola tiruan** (class kecil yang punya method `take_damage()`, `collect_ring()`, dll.) di file test atau file bantu di folder ini.

## Jangan

- Jangan mengubah `Ball` atau `GameObject`. Kalau butuh method baru di `Ball`, tulis draf Issue untuk `tim:core`.
- Jangan membaca file peta; itu tugas kelompok Level.
- Jangan membuat objek baru di luar daftar ini tanpa persetujuan Koordinator.

## Selesai kalau

Semua class ada, mengikuti kontrak, punya docstring, tampil dengan warna/gambar yang benar, efek `on_collide()` sesuai tabel, dan `pytest` lulus.
