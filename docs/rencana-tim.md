# Rencana Tim Bounce Ball

25 orang · 6 tim · 1 game berbasis OOP

## Koordinator & Integrator (2 orang)
Pegang repo GitHub, review & merge PR, rapat mingguan, jaga diagram UML sebagai kontrak antartim.

## 1 · Core & Physics (4 orang)
- Class `GameObject` (induk semua objek)
- Class `Ball`: gerak, lompat, gravitasi
- Deteksi tabrakan
- Game loop & FPS

## 2 · Objek & Rintangan (4 orang)
- `Spike`, `Ring`, `Checkpoint`
- `Enemy` & `FlyingEnemy`
- `PowerUp`
- `on_collide()` di tiap class

## 3 · Level & Kamera (4 orang)
- Class `Level` + baca peta `.txt`
- Class `Camera` (side-scroll)
- Desain 5–10 level
- Pintu keluar & pindah level

## 4 · UI, Audio & Save (4 orang)
- Menu utama & pause
- HUD: nyawa, skor, ring
- Layar game over & menang
- Suara & musik
- `SaveManager` + high score

## 5 · Aset & Dokumen (3 orang)
- Sprite & tile art
- Diagram UML class
- README & laporan
- Slide presentasi

## 6 · QA & Bug Testing (4 orang)
- Test case tiap fitur
- Main tiap level sampai tamat
- Lapor bug di GitHub Issues
- Retest setelah diperbaiki
- Unit test (pytest) untuk logika

## Alur bug
QA temukan bug → Tulis Issue + label tim → Subtim perbaiki → QA retest → Issue ditutup
(kalau retest masih gagal, kembali ke subtim)

## Tahapan
1. **Tahap 1** · Fondasi: repo, UML, `GameObject`, `Ball`
2. **Tahap 2** · Fitur: objek, level, menu, aset
3. **Tahap 3** · Integrasi + QA intens
4. **Tahap 4** · Polish, bug fix, presentasi
