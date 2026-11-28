# Kelompok 4b · Level & Kamera (4 orang)

**Peran:** membaca peta level dari file teks, membuat kamera yang mengikuti bola, dan mendesain semua level.

## Posisi dalam estafet

- **Urutan:** 4b, berjalan **bersamaan** dengan Objek & Rintangan (4a)
- **Menunggu:** Core & Physics selesai serah terima
- **Ditunggu oleh:** UI, lalu QA

## File milikmu

`game/level/` (`level.py`, `camera.py`, `__init__.py`, `maps/`).

**Jangan diubah:** `game/core/`, `game/objects/`, `game/ui/`, `tests/`, dan perpindahan level di `game.py` (milik Core).

## Pembagian dalam kelompok (saran)

| Orang | Fokus |
|---|---|
| A | `Level.load()`: membaca file dan validasi peta |
| B | `Camera`, `get_level_files()`, `Level.draw()` / `update()` / `is_complete()` |
| C | Desain `level_01` sampai `level_03` (mudah ke sedang) |
| D | Desain `level_04` sampai `level_05` (sedang ke sulit), uji semua level bisa ditamatkan |

## Sambil menunggu giliran

- Desain level di kertas berpetak atau langsung di file `.txt` memakai simbol PRD §10. Tidak perlu menunggu kode untuk ini.
- Pelajari cara membaca file teks per baris di Python (`open`, `readlines`, `strip`).
- Pelajari konsep kamera *side-scrolling*: menggambar semua objek bergeser sejauh offset.

## Checklist tugas

### Kode
- [ ] `Level.load()` membaca semua simbol PRD §10 dan membuat objek dengan class dari `game.objects`.
- [ ] Validasi peta sesuai PRD §10; peta rusak → `ValueError` dengan pesan yang menyebut baris dan kolom.
- [ ] `tiles`, `objects`, `ball_start`, `total_rings`, `width`, `height` terisi benar.
- [ ] `update()`, `draw()`, `is_complete()` sesuai kontrak.
- [ ] `get_level_files()` mengembalikan daftar file urut, path aman dijalankan dari folder mana pun.
- [ ] `Camera.update()` memusatkan bola dan tidak keluar tepi peta; `apply()` menggeser rect.
- [ ] `__init__.py` meng-export `Level`, `Camera`, `get_level_files`.

### Desain level
- [ ] `level_01.txt` sampai `level_05.txt`, makin lama makin sulit.
- [ ] Level 1 memperkenalkan gerak dan lompat; objek baru diperkenalkan satu per satu.
- [ ] Setiap level bisa ditamatkan dan semua cincin bisa diambil.
- [ ] Perbaiki bug berlabel `tim:level`.

## Serah terima

Kelima level termuat tanpa error, kamera mengikuti bola dengan mulus, setiap level sudah dicoba sampai tamat, `pytest` lulus, dan sudah di-merge ke `dev`.

## Prompt pembuka untuk ChatGPT

```
Kamu membantu kelompok Level & Kamera di proyek game Bounce Ball (Python + Pygame, mahasiswa semester 1).
Ikuti AGENTS.md, game/level/AGENTS.md, dan PRD.md yang saya tempel di bawah.
Saya hanya boleh mengubah folder game/level/.
Ikuti kontrak PRD §9.6 dan format peta PRD §10 persis. Jangan menambah simbol peta baru.
Jangan mengubah Ball, class objek, game.py, atau UI. Jelaskan kodenya supaya saya paham.

[tempel AGENTS.md]
[tempel game/level/AGENTS.md]
[tempel docs/PRD.md]
```
