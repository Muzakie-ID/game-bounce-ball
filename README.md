# Bounce Ball

Game platformer 2D ala Bounce, dibuat dengan **Python + Pygame** oleh 25 mahasiswa untuk mata kuliah pemrograman.

> README ini masih awal. Kelompok **Aset & Dokumen** akan melengkapinya dengan screenshot, kontrol, dan daftar anggota.

## Mulai dari sini

| Kamu siapa | Baca ini dulu |
|---|---|
| Semua anggota | [`docs/PRD.md`](docs/PRD.md): fitur, kontrak class, aturan Git |
| Anggota kelompok | [`docs/tim/`](docs/tim/): instruksi kelompokmu dan urutan estafet |
| Baru pakai Git | [`docs/tim/GIT.md`](docs/tim/GIT.md): clone, pull, branch, push, Pull Request |
| Pengguna AI | [`AGENTS.md`](AGENTS.md): aturan yang wajib diikuti AI |

## Menjalankan

```bash
pip install -r requirements.txt
python main.py
pytest
```

## Struktur singkat

```
game/core/      Core & Physics      (GameObject, Ball, physics, assets)
game/objects/   Objek & Rintangan   (Tile, Spike, Ring, Checkpoint, Enemy, PowerUp, ExitDoor)
game/level/     Level & Kamera      (Level, Camera, peta .txt)
game/ui/        UI, Audio & Save    (menu, HUD, layar, suara, high score)
assets/         Aset & Dokumen      (gambar, suara)
tests/          QA & Testing        (unit test, test case)
docs/           PRD, UML, instruksi kelompok, laporan
```
