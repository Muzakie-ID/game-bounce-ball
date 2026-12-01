# Instruksi Kelompok

Setiap anggota **wajib membaca** dua hal sebelum mulai: `docs/PRD.md` dan file instruksi kelompoknya sendiri.

Baru pakai Git? Baca [GIT.md](GIT.md): cara clone, pull, membuat branch sesuai kelompok, push, dan membuat Pull Request ke `dev`.

## Urutan estafet

| Urutan | Kelompok | Orang | Instruksi | Mulai setelah |
|---|---|---|---|---|
| 1 | Koordinator | 1 | [01-koordinator.md](01-koordinator.md) | Langsung |
| 2 | Aset & Dokumen | 3 | [02-aset-dokumen.md](02-aset-dokumen.md) | Repo siap |
| 3 | Core & Physics | 4 | [03-core-physics.md](03-core-physics.md) | UML disetujui |
| 4a | Objek & Rintangan | 4 | [04a-objek.md](04a-objek.md) | Core di `dev` |
| 4b | Level & Kamera | 4 | [04b-level-kamera.md](04b-level-kamera.md) | Core di `dev` |
| 5 | UI, Audio & Save | 4 | [05-ui-audio-save.md](05-ui-audio-save.md) | 4a dan 4b di `dev` |
| 6 | QA & Testing | 5 | [06-qa.md](06-qa.md) | UI tersambung |
| 7 | Rilis | Koordinator + Aset & Dokumen | — | QA menyetujui |
| | **Total** | **25** | | |

4a dan 4b berjalan bersamaan. Kelompok yang belum gilirannya mengerjakan bagian **"Sambil menunggu giliran"** di file instruksinya.

## Pakai AI?

Repo ini sudah punya file aturan yang dibaca otomatis:

| Tool | File yang dibaca |
|---|---|
| Claude Code | `CLAUDE.md` (root dan tiap folder kelompok) |
| Cursor | `AGENTS.md` dan `.cursor/rules/` |
| GitHub Copilot (VS Code) | `.github/copilot-instructions.md` dan `.github/instructions/` |
| Codex, Windsurf, dan agent lain | `AGENTS.md` (root dan tiap folder kelompok) |
| ChatGPT (web) | Tidak membaca repo. Pakai **prompt pembuka** di bagian bawah file instruksi kelompokmu. |

Buka AI dari folder kelompokmu (misalnya buka file di `game/objects/`) supaya aturan kelompokmu ikut terbaca.
