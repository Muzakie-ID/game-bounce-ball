---
applyTo: "docs/**,README.md"
---

<!-- File ini dibuat dari docs/AGENTS.md. Kalau aturan berubah, ubah docs/AGENTS.md lalu salin ulang ke sini. -->

# AGENTS.md — Folder Dokumen

Folder ini milik **Kelompok 2 · Aset & Dokumen (3 orang)**, kecuali `docs/PRD.md` yang milik **Koordinator**. Baca juga `AGENTS.md` di root dan `docs/tim/02-aset-dokumen.md`.

## Cakupan

Kamu **boleh** mengubah:
- `docs/UML.md`
- `docs/laporan/`
- `README.md` di root

Kamu **tidak boleh** mengubah:
- `docs/PRD.md` (milik Koordinator)
- `docs/tim/` (instruksi kelompok, milik Koordinator)
- `docs/AGENTS.md` dan `docs/CLAUDE.md` (aturan AI, milik Koordinator)

## `docs/UML.md`

- Tulis diagram class dengan **Mermaid** (`classDiagram`) supaya tampil langsung di GitHub.
- Isi diagram harus **sama persis** dengan kontrak PRD §9: nama class, atribut publik, method, dan parameternya.
- Tunjukkan relasi: inheritance (`GameObject <|-- Ball`, `Enemy <|-- FlyingEnemy`, dst.) dan composition (`Game *-- Level`, `Level *-- GameObject`, dst.).
- Diagram **mengikuti PRD**, bukan sebaliknya. Kalau menemukan sesuatu di PRD yang janggal, tulis catatan untuk Koordinator; jangan ubah kontrak di diagram.
- Setiap kali kontrak di PRD berubah, perbarui diagram di PR yang sama atau segera setelahnya.

## `README.md`

Berisi: deskripsi singkat game, screenshot, cara install dan menjalankan, kontrol, struktur folder, daftar anggota per kelompok, dan link ke PRD dan UML.

## Laporan dan presentasi

- Laporan di `docs/laporan/`, isinya mengikuti format dari dosen.
- Jelaskan konsep OOP dengan contoh nyata dari kode (tabel di PRD §2).
- Semua angka dan fitur yang ditulis harus sesuai dengan yang benar-benar ada di game.
