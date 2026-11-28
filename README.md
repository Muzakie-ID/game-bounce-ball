# Bounce Ball

Game platformer bola memantul berbasis **OOP** dengan **Python + Pygame**.
Dikerjakan oleh **25 orang** dalam **6 tim**.

## Menjalankan

```bash
pip install -r requirements.txt
python main.py
```

Unit test: `pip install -r requirements-dev.txt && pytest`

## Struktur folder

| Folder | Pemilik | Isi |
|---|---|---|
| `src/core/` | Tim 1 · Core & Physics | `GameObject`, `Ball`, tabrakan, game loop |
| `src/objects/` | Tim 2 · Objek & Rintangan | `Spike`, `Ring`, `Checkpoint`, `Enemy`, `FlyingEnemy`, `PowerUp` |
| `src/level/` | Tim 3 · Level & Kamera | `Level`, `Camera` |
| `levels/` | Tim 3 · Level & Kamera | Peta level `.txt` |
| `src/ui/` | Tim 4 · UI, Audio & Save | Menu, HUD, suara, `SaveManager` |
| `assets/` | Tim 5 · Aset & Dokumen | Sprite, tile, suara, musik |
| `docs/` | Tim 5 · Aset & Dokumen | UML, laporan, slide |
| `tests/` | Tim 6 · QA & Bug Testing | Unit test (pytest) |

## Dokumen

- [Rencana tim](docs/rencana-tim.md): pembagian 6 tim dan tugasnya
- [Urutan kerja](docs/urutan-kerja.md): estafet dari koordinator sampai rilis
- [Aturan kontribusi](CONTRIBUTING.md): branch, Pull Request, alur bug
