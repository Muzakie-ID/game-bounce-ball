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

## Anggota

Total 25 anggota. Nomor kelompok mengikuti PRD §7. Ketua dipilih oleh tiap kelompok.

| Kelompok | Folder | Anggota | Ketua |
|---|---|---|---|
| 1 · Koordinator (1) | repo, PRD, `docs/tim/` | Muhammad Adib Muzakki | |
| 2 · Aset & Dokumen (3) | `assets/`, `docs/` | Vincensius Dimas Mahardhika<br>Kezya Rania Lathifunnisa<br>Ardhy Muhammad Siddiq Tjindarbumi | |
| 3 · Core & Physics (4) | `game/core/` | Aisya Luthfia Noor<br>Taqiyyan Rizal Ar Rusyda<br>Zakiyyah Bintang Nur Fadhilah<br>Awan (Yusuf Candra Kurniawan) | |
| 4a · Objek & Rintangan (4) | `game/objects/` | Mukhamad Santoso Wibowo<br>Ibrahim Widiarto Putro<br>Brava Freedom Attala Willsy<br>Bagus Dwi Ariawan | |
| 4b · Level & Kamera (4) | `game/level/` | aliif muzakki<br>Ahmat Wijaya Kusuma<br>Amanda Fitri Muslimah Putri Lawira<br>Za'im Hasan | |
| 5 · UI, Audio & Save (4) | `game/ui/` | Maximillian Putu Arthur Wiradyaraka<br>moch. farouk arnaz khumaidi<br>Afifah<br>Kevin Danendra | |
| 6 · QA & Testing (5) | `tests/` | Muhammad Fida' Ihsan M.<br>Wijdan Raifu Basman<br>Muhammad Ilham Yusuf<br>Wildan Anas Purwanto<br>Aryasuta Brian Purnomo | |
