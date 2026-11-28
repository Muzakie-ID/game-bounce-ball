# Aturan Kontribusi

## Branch
- `main`: hanya berisi kode yang sudah lolos review. **Jangan push langsung ke `main`.**
- Buat branch dari `main` dengan format `<tim>/<fitur>`, contoh:
  - `core/ball-jump`
  - `objects/spike`
  - `level/camera`
  - `ui/hud`
  - `assets/ball-sprite`
  - `qa/test-ring`

## Pull Request
1. Satu PR = satu fitur/perbaikan kecil.
2. Judul jelas, contoh: `[Core] Ball bisa lompat dengan gravitasi`.
3. Tulis di deskripsi: apa yang berubah dan cara mengujinya.
4. Minimal 1 review dari Koordinator sebelum merge.
5. Ikuti nama class, atribut, dan method sesuai diagram UML (kontrak antartim).

## Alur bug
1. QA menemukan bug → buat GitHub Issue (template "Laporan Bug") + label tim.
2. Subtim memperbaiki di branch baru, lalu buka PR dengan `Fixes #<nomor issue>`.
3. QA retest. Lolos → Issue ditutup. Masih gagal → kembali ke subtim.

## Label tim
`core`, `objects`, `level`, `ui`, `assets`, `qa`
