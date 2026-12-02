# Credits Aset

Daftar sumber dan lisensi semua aset di folder `assets/` (PRD §11).

## Suara (`assets/sounds/`)

| File | Isi | Sumber | Lisensi |
|---|---|---|---|
| `jump.wav` | nada naik singkat | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `hurt.wav` | nada turun kasar | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `ring.wav` | dua nada tinggi "ting-ting" | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `checkpoint.wav` | tiga nada naik | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `powerup.wav` | sapuan nada naik | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `exit.wav` | arpeggio C mayor | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `game_over.wav` | tiga nada turun | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `win.wav` | melodi kemenangan pendek | Buatan sendiri (dibangkitkan dengan Python) | CC0 |
| `music.ogg` | *belum ada* | - | - |

Cara pembuatan: gelombang sinus/kotak sederhana ditulis dengan modul standar Python
`wave`, `math`, dan `struct` (mono, 22050 Hz, 16-bit). Tidak memakai sampel dari luar.

## Gambar (`assets/images/`)

Belum ada. Selama belum ada, game memakai kotak berwarna cadangan dari `game/config.py`.
