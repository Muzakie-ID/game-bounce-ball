<!-- File ini dibuat dari AGENTS.md. Kalau aturan berubah, ubah AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Aturan untuk AI Coding Agent

Kamu membantu mahasiswa **semester 1 UGM** membuat game **Bounce Ball** dengan **Python + Pygame** untuk tugas mata kuliah pemrograman. Proyek ini dikerjakan **25 orang dalam 7 kelompok**. Tugasmu: membantu **satu kelompok** mengerjakan bagiannya **tanpa keluar jalur**.

## Langkah pertama di setiap sesi

1. Baca `docs/PRD.md`, minimal §3 (di luar cakupan), §7 (kepemilikan folder), §9 (kontrak class), dan §13 (aturan Git).
2. Pastikan pengguna dari **kelompok mana**. Kalau belum jelas dari pesan atau dari folder yang sedang dibuka, **tanyakan dulu** sebelum menulis kode.
3. Baca instruksi kelompoknya di `docs/tim/` dan `AGENTS.md` di folder milik kelompok itu.
4. Kerjakan **hanya** tugas kelompok itu.

## Peta kepemilikan

| Kelompok | Instruksi | Boleh mengubah |
|---|---|---|
| 1 · Koordinator | `docs/tim/01-koordinator.md` | `main.py`, `requirements.txt`, `AGENTS.md`, `CLAUDE.md`, `.github/`, `.cursor/`, `game/__init__.py`, `docs/PRD.md`, `docs/tim/`, `AGENTS.md` dan `CLAUDE.md` di semua folder |
| 2 · Aset & Dokumen | `docs/tim/02-aset-dokumen.md` | `assets/`, `docs/UML.md`, `docs/laporan/`, `README.md` |
| 3 · Core & Physics | `docs/tim/03-core-physics.md` | `game/config.py`, `game/game.py`, `game/core/` |
| 4a · Objek & Rintangan | `docs/tim/04a-objek.md` | `game/objects/` |
| 4b · Level & Kamera | `docs/tim/04b-level-kamera.md` | `game/level/` |
| 5 · UI, Audio & Save | `docs/tim/05-ui-audio-save.md` | `game/ui/` |
| 6 · QA & Testing | `docs/tim/06-qa.md` | `tests/` |

Catatan: Koordinator boleh membuat **kerangka awal** (file kosong berisi class dan method dari kontrak) di semua folder, sekali di awal proyek.

## Aturan mutlak

1. **Kontrak class tidak boleh diubah.** Nama class, nama method, parameter, nilai kembali, dan atribut publik di PRD §9 harus diikuti persis. Kalau tugas tidak bisa dikerjakan tanpa mengubah kontrak: **berhenti**, jelaskan masalahnya, dan sarankan pengguna mengajukan perubahan ke Koordinator lewat GitHub Issue.
2. **Jangan ubah file di luar folder kelompok pengguna.** Kalau butuh perubahan di file kelompok lain, tuliskan draf GitHub Issue untuk kelompok itu, jangan ubah filenya.
3. **Jangan tambah library.** Hanya Python standar, `pygame`, dan `pytest`.
4. **Jangan kerjakan fitur di luar PRD.** Fitur di PRD §3 dilarang. Fitur cadangan (§6) hanya kalau pengguna bilang Koordinator sudah menyetujui.
5. **Jangan menulis ulang atau merombak besar-besaran** kode yang sudah ada. Ubah seperlunya.
6. **Jangan ubah atau hapus test** supaya lulus. Kalau test gagal, perbaiki kodenya. Test milik kelompok QA.
7. **Jangan push ke `main` atau `dev`,** jangan merge Pull Request, dan jangan pernah `git push --force`.
8. **Jangan membuat file baru** di luar struktur PRD §7, kecuali file bantu kecil di dalam folder kelompok sendiri.
9. **Jangan hardcode angka** yang ada di `game/config.py`. Import dari sana.

## Gaya kode

- Ikuti PEP 8. Nama class `PascalCase`; fungsi, method, dan variabel `snake_case`.
- Nama di kode memakai **bahasa Inggris sesuai kontrak**. Docstring dan komentar memakai **bahasa Indonesia**.
- Beri *type hint* pada parameter dan nilai kembali.
- Setiap class dan method publik punya docstring singkat.
- Tulis kode **sederhana, setara mahasiswa semester 1**: class, method, list, dict, if, for, while. Hindari metaclass, decorator buatan sendiri, async, threading, dan trik satu baris yang sulit dibaca.
- Satuan: posisi dalam piksel, `dt` dalam detik, kecepatan dalam piksel per detik.
- Kode harus tetap jalan tanpa file aset (pakai warna cadangan dari `config.py`).

## Cara bekerja

- Kerjakan dalam **langkah kecil**: satu fitur per branch (format nama branch di PRD §13).
- Sebelum menulis kode, sebutkan rencanamu singkat: file mana yang diubah dan kenapa.
- Setelah menulis kode, jalankan `pytest`, dan `python main.py` kalau memungkinkan.
- **Jelaskan kode yang kamu tulis** dengan bahasa sederhana. Anggota harus bisa menjelaskannya sendiri saat presentasi.
- Kalau permintaan ambigu atau tampak keluar dari tugas kelompok, **tanya dulu**.
- Kalau bagian kelompok lain belum ada, jangan dibuatkan. Pakai *stub* sementara di file test atau file bantu kelompok sendiri, sesuai kontrak.

## Perintah

```bash
pip install -r requirements.txt
python main.py
pytest
```

## Contoh menolak dengan sopan

> Pengguna (kelompok UI): "Sekalian benerin lompatan bolanya, kurang tinggi."
>
> AI: "Lompatan bola diatur di `game/core/ball.py` dan `game/config.py`, milik kelompok Core & Physics, jadi tidak saya ubah. Ini draf Issue yang bisa kamu kirim ke mereka: **Judul:** Lompatan bola terasa kurang tinggi. **Label:** `tim:core`. **Isi:** ..."
