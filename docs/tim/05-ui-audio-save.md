# Kelompok 5 · UI, Audio & Save (4 orang)

**Peran:** semua yang dilihat dan didengar pemain di luar dunia game: menu, HUD, layar game over dan menang, suara, musik, dan penyimpanan high score.

## Posisi dalam estafet

- **Urutan:** 5
- **Menunggu:** Objek (4a) dan Level (4b) sudah di `dev`, supaya UI bisa disambungkan ke game yang benar-benar jalan
- **Ditunggu oleh:** QA (yang menguji game lengkap)

Class UI bisa **dibuat lebih awal** karena kontraknya tidak bergantung pada kelompok lain. Yang menunggu hanya tahap **penyambungan** ke game.

## File milikmu

`game/ui/` (`menu.py`, `hud.py`, `screens.py`, `audio.py`, `save_manager.py`, `__init__.py`).

**Jangan diubah:** `game/game.py` (milik Core), `game/core/`, `game/objects/`, `game/level/`, `tests/`.

## Pembagian dalam kelompok (saran)

| Orang | Fokus |
|---|---|
| A | `MainMenu`, `PauseMenu` |
| B | `HUD`, `GameOverScreen`, `WinScreen` |
| C | `AudioManager` |
| D | `SaveManager`, lalu memimpin penyambungan UI ke `game.py` bersama Core |

## Sambil menunggu giliran

- Sketsa tampilan menu, HUD, dan layar akhir di kertas atau Figma.
- Pelajari `pygame.font`, `pygame.mixer`, dan modul `json`.
- `SaveManager` dan `AudioManager` bisa langsung dibuat dan diuji karena tidak butuh kode kelompok lain.

## Checklist tugas

### Class UI
- [ ] `MainMenu`: pilihan Mulai dan Keluar, navigasi ↑/↓ dan Enter, tampilkan high score.
- [ ] `PauseMenu`: Lanjut dan Ke Menu; tombol Esc juga berarti Lanjut (`"resume"`).
- [ ] `HUD`: nyawa, skor, cincin `diambil/total`, nomor level.
- [ ] `GameOverScreen`: skor, high score, pilihan Ulangi dan Ke Menu (Ulangi = permainan baru dari level 1, PRD §9.8).
- [ ] `WinScreen`: skor, high score, tulisan "Rekor baru!" kalau `new_record`.
- [ ] `AudioManager`: putar suara berdasarkan nama, musik latar berulang, file hilang tidak membuat error.
- [ ] `SaveManager`: baca/tulis `save.json`, file hilang atau rusak tidak membuat error.
- [ ] `__init__.py` meng-export semua class.

### Penyambungan (setelah 4a dan 4b di `dev`)
- [ ] Bersama Core: `game.py` memakai semua class UI untuk setiap state.
- [ ] Setiap nama dari `ball.pop_events()` memutar suara yang sesuai.
- [ ] Skor akhir dicek dengan `update_high_score()` saat game over dan menang.
- [ ] Perbaiki bug berlabel `tim:ui`.

## Serah terima

Alur lengkap berjalan: menu → main → pause → lanjut → game over atau menang → kembali ke menu. High score tetap ada setelah game ditutup dan dibuka lagi. Suara berbunyi saat lompat, ambil cincin, dan kena damage. `pytest` lulus dan sudah di-merge ke `dev`.

## Prompt pembuka untuk ChatGPT

```
Kamu membantu kelompok UI, Audio & Save di proyek game Bounce Ball (Python + Pygame, mahasiswa semester 1).
Ikuti AGENTS.md, game/ui/AGENTS.md, dan PRD.md yang saya tempel di bawah.
Saya hanya boleh mengubah folder game/ui/.
Ikuti kontrak PRD §9.7 persis. handle_event() hanya mengembalikan string, tidak mengubah state game.
UI hanya membaca data bola, tidak mengubahnya. Jangan menambah library selain pygame.
Jangan mengubah game.py; kalau perlu, buatkan draf Issue untuk kelompok Core. Jelaskan kodenya supaya saya paham.

[tempel AGENTS.md]
[tempel game/ui/AGENTS.md]
[tempel docs/PRD.md]
```
