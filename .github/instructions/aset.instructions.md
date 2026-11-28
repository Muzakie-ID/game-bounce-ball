---
applyTo: "assets/**"
---

<!-- File ini dibuat dari assets/AGENTS.md. Kalau aturan berubah, ubah assets/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Aset

Folder ini milik **Kelompok 2 · Aset & Dokumen (3 orang)**. Baca juga `AGENTS.md` di root dan `docs/tim/02-aset-dokumen.md`.

## Cakupan

Kamu **hanya boleh** mengubah `assets/` (gambar, suara, dan `CREDITS.md`). Folder ini tidak berisi kode Python.

## Daftar aset (PRD §11)

**Gambar** — `assets/images/`, PNG transparan, 48×48 piksel kecuali disebut lain:

| Nama file | Untuk |
|---|---|
| `ball.png` | Bola pemain |
| `tile.png` | Lantai/dinding |
| `spike.png` | Duri |
| `ring.png` | Cincin |
| `checkpoint.png` | Checkpoint belum aktif |
| `checkpoint_active.png` | Checkpoint sudah aktif |
| `enemy.png` | Musuh darat |
| `flying_enemy.png` | Musuh terbang |
| `powerup_jump.png` | Power-up lompat tinggi |
| `powerup_life.png` | Power-up nyawa |
| `exit.png` | Pintu keluar |
| `background.png` | Latar, 960×540 |

**Suara** — `assets/sounds/`:
`jump.wav`, `hurt.wav`, `ring.wav`, `checkpoint.wav`, `powerup.wav`, `exit.wav`, `game_over.wav`, `win.wav`, `music.ogg`.

## Aturan

- **Nama file harus persis** seperti tabel (huruf kecil, garis bawah). Kode memanggil aset berdasarkan nama ini.
- Gaya visual konsisten: palet warna dan ketebalan garis yang sama untuk semua gambar.
- Hanya aset buatan sendiri atau berlisensi bebas (CC0 atau sejenisnya). Catat sumber dan lisensi setiap aset di `assets/CREDITS.md`.
- Ukuran file kecil: gambar < 50 KB, efek suara < 200 KB, musik < 3 MB.
- Jangan menambah aset yang tidak ada di daftar tanpa persetujuan Koordinator.

## Kalau AI diminta membantu

AI di folder ini membantu **merencanakan** aset (palet warna, daftar periksa ukuran, isi `CREDITS.md`) atau menulis **skrip kecil sekali pakai** untuk mengecek ukuran file. Skrip seperti itu tidak di-commit ke repo. Jangan menulis kode game di sini.
