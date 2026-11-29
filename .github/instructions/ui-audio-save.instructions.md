---
applyTo: "game/ui/**"
---

<!-- File ini dibuat dari game/ui/AGENTS.md. Kalau aturan berubah, ubah game/ui/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder UI, Audio & Save

Folder ini milik **Kelompok 5 · UI, Audio & Save (4 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/05-ui-audio-save.md`.

## Cakupan

Kamu **hanya boleh** mengubah `game/ui/` (`menu.py`, `hud.py`, `screens.py`, `audio.py`, `save_manager.py`, `__init__.py`).

## Yang kamu buat (salinan ringkas PRD §9.7)

Kalau ada perbedaan, **PRD yang menang**.

```python
# menu.py
class MainMenu:
    def handle_event(self, event) -> str | None     # "start" | "quit" | None
    def draw(self, surface, high_score: int) -> None
class PauseMenu:
    def handle_event(self, event) -> str | None     # "resume" (Lanjut atau Esc) | "menu" | None
    def draw(self, surface) -> None

# hud.py
class HUD:
    def draw(self, surface, ball, level_number: int, total_rings: int) -> None
        # tampilkan: nyawa, skor, cincin (ball.rings_collected / total_rings), nomor level

# screens.py
class GameOverScreen:
    def handle_event(self, event) -> str | None     # "retry" | "menu" | None
    def draw(self, surface, score: int, high_score: int) -> None
class WinScreen:
    def handle_event(self, event) -> str | None     # "menu" | None
    def draw(self, surface, score: int, high_score: int, new_record: bool) -> None

# audio.py
class AudioManager:
    def __init__(self, enabled: bool = True) -> None
    def play_sound(self, name: str) -> None         # tidak ada -> diam, TIDAK error
    def play_music(self, name: str = "music", loop: bool = True) -> None
    def stop_music(self) -> None

# save_manager.py
class SaveManager:
    def __init__(self, path: str = SAVE_FILE) -> None
    def load(self) -> dict                          # tidak ada / rusak -> {"high_score": 0}
    def save(self, data: dict) -> None
    def get_high_score(self) -> int
    def update_high_score(self, score: int) -> bool # True kalau rekor baru, langsung disimpan
```

## Catatan teknis

- Menu dikendalikan keyboard: ↑/↓ memilih, Enter menjalankan. Di `PauseMenu`, tombol Esc juga mengembalikan `"resume"`. `handle_event()` hanya **mengembalikan string**; yang memindahkan state adalah `Game` (milik Core).
- Font: `pygame.font.Font(None, ukuran)`. Tidak perlu file font.
- Ukuran dan warna diambil dari `config.py` (`SCREEN_WIDTH`, `SCREEN_HEIGHT`, `COLOR_TEXT`, dll.).
- `AudioManager` memakai `load_sound()` dari `game.core.assets` dan menyimpan suara yang sudah dimuat di dict supaya tidak dimuat ulang. Kalau mixer gagal diinisialisasi, semua method diam saja.
- Nama suara sama dengan nama kejadian dari `Ball.emit()`: `jump`, `hurt`, `ring`, `checkpoint`, `powerup`, plus `exit` (diputar `Game` saat level selesai), `game_over`, `win`, dan musik `music`. Kapan `Game` memutar `game_over`, `win`, `play_music()`, dan `stop_music()` ada di tabel suara PRD §9.8.
- `SaveManager` hanya memakai modul `json` dan `os`.
- HUD hanya **membaca** atribut bola. Jangan pernah mengubah bola dari UI.

## Jangan

- Jangan mengubah `game/game.py`. Untuk menyambungkan UI ke game, kirim draf Issue atau kerja bersama kelompok Core saat tahap integrasi.
- Jangan menambah library font, GUI, atau audio lain.
- Jangan menyimpan data selain yang ada di kontrak (tidak ada akun, login, atau online leaderboard).

## Selesai kalau

Semua class mengikuti kontrak, menu bisa dinavigasi keyboard, HUD menampilkan data yang benar, suara yang hilang tidak membuat error, high score tersimpan dan terbaca lagi setelah game ditutup, dan `pytest` lulus.
