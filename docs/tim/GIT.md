# Panduan Git untuk Semua Kelompok

Repo: https://github.com/tri26-b2/game-bounce-ball

**Tiga aturan utama:**
1. **Jangan pernah push ke `main` atau `dev`.** Selalu kerja di branch sendiri, lalu buat Pull Request (PR) ke `dev`.
2. **Hanya ubah file milik kelompokmu** (lihat tabel di bagian 3).
3. **Selalu mulai dari `dev` terbaru** sebelum membuat branch baru.

Pengguna Windows: jalankan semua perintah di **Git Bash**. Kalau `python` tidak dikenali, pakai `py`.

---

## 1. Persiapan (sekali saja)

### 1a. Kenalkan diri ke Git
```bash
git config --global user.name "Nama Lengkap Kamu"
git config --global user.email "email-github-kamu@contoh.com"
```
Pakai email yang sama dengan akun GitHub supaya commit tercatat atas namamu.

### 1b. Clone repo
```bash
git clone https://github.com/tri26-b2/game-bounce-ball.git
cd game-bounce-ball
git checkout dev
```

### 1c. Pasang library dan coba jalankan
```bash
pip install -r requirements.txt
python main.py
pytest
```
Kalau `python main.py` membuka jendela biru dengan bola merah, berarti siap.

---

## 2. Alur kerja setiap kali mulai tugas baru

```bash
# 1. Pindah ke dev dan ambil versi terbaru
git checkout dev
git pull

# 2. Buat branch baru untuk tugasmu (lihat nama branch di bagian 3)
git checkout -b objek/tile-spike-ring

# 3. ... coding ...

# 4. Cek kode
pytest
python main.py

# 5. Lihat file apa saja yang berubah
git status

# 6. Tambahkan HANYA file milikmu (jangan pakai "git add ." kalau tidak yakin)
git add game/objects/tile.py game/objects/spike.py game/objects/ring.py

# 7. Commit dengan format "<kelompok>: <apa yang diubah>"
git commit -m "objek: tambah konstruktor Tile, Spike, dan Ring"

# 8. Kirim branch ke GitHub (pertama kali pakai -u)
git push -u origin objek/tile-spike-ring
```

### 9. Buat Pull Request
1. Buka https://github.com/tri26-b2/game-bounce-ball
2. Klik tombol kuning **"Compare & pull request"** yang muncul.
3. **Pastikan `base: dev`** (bukan `main`) dan `compare:` berisi branch kamu.
4. Isi template PR (kelompok, apa yang diubah, checklist).
5. Minta **1 teman sekelompok** me-review.
6. Koordinator yang menekan tombol merge. Jangan merge sendiri.

### Kalau ada perbaikan setelah PR dibuka
Cukup commit dan push lagi di branch yang sama. PR otomatis ter-update.
```bash
git add game/objects/ring.py
git commit -m "objek: perbaiki Ring tidak hilang setelah diambil"
git push
```

---

## 3. Nama branch dan file per kelompok

Format branch: `<kelompok>/<fitur>`, huruf kecil, pakai tanda `-`. **Satu branch = satu fitur kecil.**

### Aset & Dokumen: boleh ubah `assets/`, `docs/UML.md`, `docs/laporan/`, `README.md`
| Tugas | Branch |
|---|---|
| Gambar / sprite | `aset/sprites` |
| Suara dan musik | `aset/suara` |
| README | `aset/readme` |
| Laporan | `aset/laporan` |

### Core & Physics: boleh ubah `game/config.py`, `game/game.py`, `game/core/`
| Tugas | Branch |
|---|---|
| Integrasi Level & Camera ke game | `core/integrasi-level` |
| Integrasi UI, menu, dan suara | `core/integrasi-ui` |

### Objek & Rintangan: boleh ubah `game/objects/`
| Anggota | PR 1 (konstruktor) | PR 2 (perilaku) |
|---|---|---|
| Mukhamad | `objek/konstruktor-tile-spike-ring` | `objek/tile-spike-ring` |
| Ibrahim | `objek/konstruktor-checkpoint-exit` | `objek/checkpoint-exit` |
| Brava | `objek/konstruktor-enemy` | `objek/enemy` |
| Bagus | `objek/konstruktor-powerup` | `objek/powerup` |

### Level & Kamera: boleh ubah `game/level/`
| Anggota | Branch |
|---|---|
| Aliif | `level/load` |
| Ahmat | `level/camera` |
| Amanda | `level/peta-1-3` |
| Za'im | `level/peta-4-5` |

### UI, Audio & Save: boleh ubah `game/ui/`
| Tugas | Branch |
|---|---|
| `SaveManager` | `ui/save-manager` |
| `AudioManager` | `ui/audio` |
| `MainMenu`, `PauseMenu` | `ui/menu` |
| `HUD` | `ui/hud` |
| `GameOverScreen`, `WinScreen` | `ui/screens` |

### QA & Testing: boleh ubah `tests/`
| Tugas | Branch |
|---|---|
| Test case manual | `qa/test-cases` |
| Test Ball dan physics | `qa/test-ball` |
| Test objek | `qa/test-objek` |
| Test Level dan Camera | `qa/test-level` |
| Test SaveManager | `qa/test-save` |

### Perbaikan bug (semua kelompok)
Format: `fix/<nomor-issue>-<singkat>`, misalnya `fix/12-ring-dobel`. Di deskripsi PR tulis `Closes #12`.

---

## 4. Branch saya ketinggalan dari `dev`

Kalau PR teman sudah di-merge dan kamu butuh kodenya:
```bash
git checkout dev
git pull
git checkout objek/enemy        # kembali ke branch kamu
git merge dev                   # gabungkan perubahan terbaru dev
git push
```
**Jangan pakai `git rebase` atau `git push --force`.**

---

## 5. Kalau terjadi konflik saat `git merge dev`

1. `git status` menampilkan file yang konflik.
2. Buka file itu dan cari tanda `<<<<<<<`, `=======`, `>>>>>>>`.
3. **Kalau file itu milik kelompokmu:** pilih isi yang benar, hapus tanda-tandanya, lalu:
   ```bash
   git add <nama-file>
   git commit
   git push
   ```
4. **Kalau file itu milik kelompok lain:** jangan diselesaikan sendiri. Batalkan dengan `git merge --abort`, lalu hubungi kelompok pemiliknya atau Koordinator.

---

## 6. Masalah yang sering terjadi

### "Saya tidak sengaja coding di `dev`" (belum commit)
```bash
git checkout -b objek/tile-spike-ring   # perubahan ikut pindah ke branch baru
```

### "Saya sudah commit di `dev`" (belum push)
```bash
git branch objek/tile-spike-ring        # simpan commit ke branch baru
git reset --hard origin/dev             # kembalikan dev seperti semula
git checkout objek/tile-spike-ring
```
Kalau ragu, **tanya Koordinator dulu** sebelum menjalankan `reset`.

### "Push ditolak" (`rejected`)
Biasanya karena mencoba push ke `dev` atau `main` yang terlindungi. Cek branch kamu:
```bash
git branch          # tanda * = branch aktif
```
Kalau ternyata di `dev`, pakai cara di atas untuk memindahkan perubahan ke branch sendiri.

### "Saya mengubah file kelompok lain tanpa sengaja"
```bash
git checkout -- <nama-file>     # kembalikan file itu (belum commit)
```

### Jangan commit file ini
`save.json`, folder `__pycache__/`, `.venv/`, file latihan pribadi. Sebagian sudah diabaikan otomatis oleh `.gitignore`. Cek selalu dengan `git status` sebelum `git add`.

---

## 7. Perintah cepat

| Mau apa | Perintah |
|---|---|
| Lihat branch aktif | `git branch` |
| Lihat file yang berubah | `git status` |
| Lihat isi perubahan | `git diff` |
| Lihat riwayat commit | `git log --oneline -10` |
| Ambil versi terbaru dev | `git checkout dev` lalu `git pull` |
| Buat branch baru | `git checkout -b <kelompok>/<fitur>` |
| Pindah branch | `git checkout <nama-branch>` |
| Push pertama kali | `git push -u origin <nama-branch>` |
| Push berikutnya | `git push` |
| Gabungkan dev ke branch kamu | `git merge dev` |
