# Kelompok 2 · Aset & Dokumen (3 orang)

**Peran:** membuat diagram UML yang menjadi kontrak bersama, semua gambar dan suara, README, laporan, dan slide presentasi.

## Posisi dalam estafet

- **Urutan:** 2 (setelah Koordinator), lalu muncul lagi di urutan 7 (laporan dan slide)
- **Menunggu:** Koordinator selesai menyiapkan repo
- **Ditunggu oleh:** Core & Physics. UML harus disetujui sebelum Core mulai coding.

## File milikmu

`assets/`, `docs/UML.md`, `docs/laporan/`, `README.md`.

**Jangan diubah:** `docs/PRD.md` dan `docs/tim/` (milik Koordinator), semua folder `game/`, `tests/`.

## Pembagian dalam kelompok (saran)

| Orang | Fokus |
|---|---|
| A | Dokumen: `UML.md`, `README.md`, laporan |
| B | Gambar: semua sprite dan background |
| C | Suara dan musik, `CREDITS.md`, membantu B |

Slide presentasi dikerjakan bertiga di akhir.

## Checklist tugas

### Urutan 2 — UML (prioritas utama)
- [x] Ubah kontrak PRD §9 menjadi diagram Mermaid `classDiagram` di `docs/UML.md`.
- [x] Tunjukkan semua relasi inheritance dan composition.
- [ ] Minta persetujuan Koordinator dan ketua setiap kelompok (komentar "Setuju" di Pull Request).

### Aset (bisa langsung jalan, tidak menunggu siapa pun)
- [ ] Tentukan palet warna dan gaya gambar, tulis di `assets/CREDITS.md` bagian atas.
- [ ] Buat semua gambar di PRD §11 dengan nama file persis.
- [ ] Buat atau cari semua suara di PRD §11 (berlisensi bebas), catat sumbernya di `assets/CREDITS.md`.
- [ ] Cek ukuran: gambar 48×48 (background 960×540), file kecil.

### Dokumen
- [ ] `README.md`: deskripsi, cara install dan menjalankan, kontrol, struktur folder, anggota per kelompok, link ke PRD dan UML.
- [ ] Perbarui `UML.md` setiap kali kontrak berubah.
- [ ] Ambil screenshot game untuk README dan slide.

### Urutan 7 — Laporan dan presentasi
- [ ] Laporan di `docs/laporan/` sesuai format dosen.
- [ ] Slide presentasi: gambaran game, pembagian tim, diagram UML, contoh konsep OOP dari kode, demo, kendala dan solusi.

## Serah terima

- **UML:** `docs/UML.md` sudah di-merge ke `dev` dan disetujui Koordinator serta semua ketua kelompok. Setelah itu Core boleh mulai.
- **Aset:** semua file di PRD §11 ada dengan nama dan ukuran yang benar.

## Prompt pembuka untuk ChatGPT

```
Kamu membantu kelompok Aset & Dokumen di proyek game Bounce Ball (Python + Pygame).
Ikuti AGENTS.md, docs/AGENTS.md, dan PRD.md yang saya tempel di bawah.
Tugasmu hanya: membuat diagram UML Mermaid yang SAMA PERSIS dengan kontrak PRD §9,
membantu README, laporan, slide, dan perencanaan aset.
Jangan menulis kode game. Jangan mengubah atau "memperbaiki" kontrak class.

[tempel AGENTS.md]
[tempel docs/AGENTS.md]
[tempel docs/PRD.md]
```
