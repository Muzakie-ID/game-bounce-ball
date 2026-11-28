# Urutan Kerja Tim Bounce Ball

Mulai dari koordinator, lalu estafet sampai QA.

1. **Koordinator (2 orang)**: buat repo GitHub, struktur folder, aturan branch & Pull Request
2. **Aset & Dokumen (3 orang)**: buat diagram UML class (nama class, atribut, method). Ini kontrak semua tim
3. **Core & Physics (4 orang)**: `GameObject` + `Ball` bisa gerak & lompat, lalu tabrakan & game loop
4. Berjalan bersamaan:
   - **4a · Objek (4 orang)**: `Spike`, `Ring`, `Checkpoint`, `Enemy`, `PowerUp`
   - **4b · Level & Kamera (4 orang)**: class `Level` baca peta `.txt`, `Camera`, desain level
5. **UI, Audio & Save (4 orang)**: menu, HUD (nyawa, skor, ring), suara, `SaveManager`
6. **QA & Testing (4 orang)**: uji game gabungan. Bug dikirim balik ke tim pembuatnya lewat GitHub Issue
7. **Rilis**: koordinator merge ke `main`, Tim Dokumen buat laporan & slide

## Sambil menunggu giliran
| Tim | Kegiatan |
|---|---|
| Aset & Dokumen | Mulai gambar sprite bola, tile & objek |
| Core & Physics | Belajar Pygame: window, gambar, input keyboard |
| Objek / Level | Objek: daftar objek & efeknya · Level: desain peta di kertas / `.txt` |
| UI, Audio & Save | Sketsa menu & HUD, cari musik & efek suara |
| QA & Testing | Tulis test case dari diagram UML |
