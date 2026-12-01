# Kelompok 3 · Core & Physics (4 orang)

**Peran:** membuat fondasi game: class induk `GameObject`, bola pemain `Ball`, fisika (gravitasi dan tabrakan), pemuat aset, dan game loop.

## Posisi dalam estafet

- **Urutan:** 3
- **Menunggu:** Koordinator (repo dan kerangka file) dan Aset & Dokumen (UML disetujui)
- **Ditunggu oleh:** Objek & Rintangan, Level & Kamera, dan UI. Mereka butuh `GameObject` dan `Ball`.

Kamu ada di **jalur paling kritis**. Fokus selesaikan target serah terima dulu sebelum memoles.

## File milikmu

`game/config.py`, `game/game.py`, `game/core/` (`assets.py`, `game_object.py`, `ball.py`, `physics.py`, `__init__.py`).

**Jangan diubah:** `game/objects/`, `game/level/`, `game/ui/`, `tests/`, dan file root.

## Pembagian dalam kelompok (saran)

| Orang | Fokus |
|---|---|
| A | `config.py`, `assets.py`, `GameObject` |
| B | `Ball`: input, lompat, gravitasi, nyawa, skor, `emit`/`pop_events` |
| C | `physics.py`: `move_and_collide()` |
| D | `game.py`: game loop, state, level uji sementara, lalu integrasi dengan Level dan UI |

## Sambil menunggu giliran

- Pelajari dasar Pygame: membuka window, game loop, `clock.tick()`, menggambar kotak, membaca keyboard.
- Baca kontrak PRD §9.1–9.4 dan §9.8 sampai paham.
- Coba buat bola yang jatuh dan memantul di **file latihan pribadi** (jangan di-commit).

## Checklist tugas

### Target serah terima (kerjakan dulu)
- [x] `config.py` berisi semua konstanta PRD §8.
- [x] `load_image()` dan `load_sound()`: file tidak ada → `None`, tidak error.
- [x] `GameObject`: `rect`, `image`, `active`, `update()`, `draw()` (gambar atau kotak warna), `on_collide()`.
- [x] `Ball`: semua atribut dan method kontrak.
- [x] `move_and_collide()`: bola mendarat di lantai, tidak tembus dinding, kepala menabrak atap.
- [x] `Game`: window terbuka, loop 60 FPS, level uji sementara berupa lantai, bola bisa gerak dan lompat.
- [x] Merge ke `dev` dan umumkan ke Koordinator.

### Setelah serah terima
- [ ] Ganti level uji dengan `Level` asli begitu kelompok Level siap.
- [ ] Ikuti urutan frame PRD §9.8: panggil `on_collide()` semua objek, cek jatuh dari peta, kirim kejadian ke `AudioManager`.
- [ ] Putar suara `exit`, `game_over`, `win`, serta `play_music()`/`stop_music()` sesuai tabel suara PRD §9.8.
- [ ] Atur state: `menu`, `playing`, `paused`, `game_over`, `win`, dan perpindahan level memakai `get_level_files()`, sesuai tabel perpindahan state PRD §9.8.
- [ ] Saat integrasi, bekerja bersama Koordinator dan kelompok UI untuk menyambungkan menu, HUD, dan layar.
- [ ] Perbaiki bug berlabel `tim:core`.

## Serah terima

`python main.py` menampilkan bola yang bisa bergerak kiri-kanan dan melompat di lantai, tidak tembus tile, `pytest` lulus, dan sudah di-merge ke `dev`. Umumkan di grup supaya Objek dan Level mulai.

## Prompt pembuka untuk ChatGPT

```
Kamu membantu kelompok Core & Physics di proyek game Bounce Ball (Python + Pygame, mahasiswa semester 1).
Ikuti AGENTS.md, game/core/AGENTS.md, dan PRD.md yang saya tempel di bawah.
Saya hanya boleh mengubah game/config.py, game/game.py, dan game/core/.
Ikuti kontrak PRD §9 persis: jangan ganti nama class, method, parameter, atau atribut.
Tulis kode sederhana, beri docstring bahasa Indonesia, dan jelaskan kodenya supaya saya paham.
Jangan membuat class milik kelompok lain (objek, Level, Camera, UI).

[tempel AGENTS.md]
[tempel game/core/AGENTS.md]
[tempel docs/PRD.md]
```
