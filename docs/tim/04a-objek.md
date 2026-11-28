# Kelompok 4a · Objek & Rintangan (4 orang)

**Peran:** membuat semua objek di dalam level: lantai, duri, cincin, checkpoint, musuh, power-up, dan pintu keluar. Kelompok ini adalah **pusat penilaian OOP** (inheritance dan polymorphism).

## Posisi dalam estafet

- **Urutan:** 4a, berjalan **bersamaan** dengan Level & Kamera (4b)
- **Menunggu:** Core & Physics selesai serah terima (`GameObject` dan `Ball` sudah di `dev`)
- **Ditunggu oleh:** UI, lalu QA

## File milikmu

`game/objects/` (`tile.py`, `spike.py`, `ring.py`, `checkpoint.py`, `enemy.py`, `powerup.py`, `exit_door.py`, `__init__.py`).

**Jangan diubah:** `game/core/` (termasuk `Ball` dan `GameObject`), `game/level/`, `game/ui/`, `tests/`.

## Pembagian dalam kelompok (saran)

| Orang | Fokus |
|---|---|
| A | `Tile`, `Spike`, `Ring` |
| B | `Checkpoint`, `ExitDoor` |
| C | `Enemy`, `FlyingEnemy` |
| D | `PowerUp`, `__init__.py`, level uji untuk mencoba semua objek, membantu review |

## Sambil menunggu giliran

- Pelajari inheritance dan `super().__init__()` di Python.
- Baca kontrak `Ball` (PRD §9.3) dan tabel objek (PRD §9.5).
- Tulis di kertas: setiap objek, efeknya saat disentuh, dan method `Ball` mana yang dipanggil.

## Checklist tugas

- [ ] Setiap class turunan `GameObject`, memanggil `super().__init__(x, y)`.
- [ ] Setiap class mengisi atribut class `color` dan `image_name`.
- [ ] `on_collide(ball)` sesuai tabel PRD §9.5, mengubah bola **hanya lewat method `Ball`**.
- [ ] `Ring` dan `PowerUp` menjadi `active = False` setelah diambil.
- [ ] `Checkpoint` hanya aktif sekali dan gambarnya berganti.
- [ ] `Enemy` mondar-mandir sejauh `distance`; `FlyingEnemy` override `update()` jadi naik-turun.
- [ ] `PowerUp` menerima `kind` `"jump"` atau `"life"`.
- [ ] `__init__.py` meng-export semua class.
- [ ] Docstring bahasa Indonesia di setiap class dan method.
- [ ] Perbaiki bug berlabel `tim:objek`.

## Serah terima

Semua objek muncul di level uji (dari `Level` asli kalau sudah ada, atau level uji di `game.py` milik Core), efek setiap objek benar saat disentuh bola, `pytest` lulus, dan sudah di-merge ke `dev`.

## Prompt pembuka untuk ChatGPT

```
Kamu membantu kelompok Objek & Rintangan di proyek game Bounce Ball (Python + Pygame, mahasiswa semester 1).
Ikuti AGENTS.md, game/objects/AGENTS.md, dan PRD.md yang saya tempel di bawah.
Saya hanya boleh mengubah folder game/objects/.
Semua class harus turunan GameObject dan mengikuti kontrak PRD §9.5 persis.
Ubah bola hanya lewat method Ball, jangan mengubah atributnya langsung.
Jangan mengubah Ball, GameObject, Level, atau UI. Jelaskan kodenya supaya saya paham.

[tempel AGENTS.md]
[tempel game/objects/AGENTS.md]
[tempel docs/PRD.md]
```
