"""Class Level dan get_level_files (PRD §9.6, §10). Milik Level & Kamera."""
from __future__ import annotations

import glob
import os
from typing import TYPE_CHECKING

import pygame
from game.config import TILE_SIZE
from game.core.game_object import GameObject
from game.objects import (
    Tile,
    Spike,
    Ring,
    Checkpoint,
    Enemy,
    FlyingEnemy,
    PowerUp,
    ExitDoor,
)

if TYPE_CHECKING:
    from game.core.ball import Ball
    from game.level.camera import Camera


class Level:
    """Satu level: membaca peta .txt dan menyimpan semua objek.

    Atribut: tiles, objects, ball_start, total_rings, width, height.
    """
    tiles: list[Tile]
    objects: list[GameObject]
    ball_start: tuple[int, int]
    total_rings: int
    width: int
    height: int

    def __init__(self, path: str) -> None:
        """Siapkan atribut lalu panggil self.load(path)."""

        self.tiles = []
        self.objects = []

        self.ball_start = (0, 0)
        self.total_rings = 0

        self.width = 0
        self.height = 0

        self.load(path)

    def load(self, path: str) -> None:
        """Baca file peta dan validasi formatnya."""

        with open(path, "r", encoding="utf-8") as file:
            rows = [line.rstrip("\r\n") for line in file]

        # Abaikan baris kosong di akhir file
        while rows and rows[-1] == "":
            rows.pop()

        # 2. Pastikan peta tidak kosong
        if not rows or not rows[0]:
            raise ValueError(
                f"{path}: peta kosong atau baris pertama kosong "
                "(baris 1, kolom 1)."
            )

        # 3. Tentukan panjang baris pertama
        row_length = len(rows[0])

        # 4. Simbol yang diizinkan menurut PRD
        allowed_symbols = {
            "#", ".", " ", "B", "o",
            "^", "C", "E", "F", "J", "L", "X"
        }

        # 5. Validasi seluruh baris
        ring_count = 0

        for row_index, row in enumerate(rows):

            # Semua baris harus sama panjang
            if len(row) != row_length:
                kolom_error = min(len(row), row_length) + 1
                raise ValueError(
                    f"{path}: panjang baris {row_index + 1} berbeda "
                    f"(kolom {kolom_error})."
                )

            # Tepi kiri dan kanan harus berupa #
            if row[0] != "#":
                raise ValueError(
                    f"{path}: tepi kiri baris {row_index + 1} "
                    f"harus '#', kolom 1."
                )

            if row[-1] != "#":
                raise ValueError(
                    f"{path}: tepi kanan baris {row_index + 1} "
                    f"harus '#', kolom {len(row)}."
                )

            # Periksa setiap simbol
            for col_index, symbol in enumerate(row):

                if symbol not in allowed_symbols:
                    raise ValueError(
                        f"{path}: simbol tidak dikenal '{symbol}' "
                        f"di baris {row_index + 1}, "
                        f"kolom {col_index + 1}."
                    )

                # Hitung cincin untuk validasi dan total level
                if symbol == "o":
                    ring_count += 1

        # 6. Baris paling bawah hanya boleh berisi #, . atau spasi
        if any(symbol not in {"#", ".", " "} for symbol in rows[-1]):
            invalid_symbol = next(
                symbol for symbol in rows[-1]
                if symbol not in {"#", ".", " "}
            )
            column_error = rows[-1].index(invalid_symbol) + 1
            raise ValueError(
                f"{path}: simbol '{invalid_symbol}' tidak diperbolehkan "
                f"di baris {len(rows)}, kolom {column_error} "
                "pada baris paling bawah."
            )

        # 7. Validasi posisi dan jumlah objek wajib
        full_map = "".join(rows)

        if full_map.count("B") != 1:
            if full_map.count("B") > 1:
                extra_index = full_map.find("B", full_map.find("B") + 1)
                raise ValueError(
                    f"{path}: jumlah simbol 'B' harus tepat satu; "
                    f"kemunculan berlebih di baris "
                    f"{extra_index // row_length + 1}, "
                    f"kolom {extra_index % row_length + 1}."
                )
            raise ValueError(
                f"{path}: simbol 'B' tidak ditemukan pada seluruh peta; "
                "harus tepat satu."
            )

        if full_map.count("X") != 1:
            if full_map.count("X") > 1:
                extra_index = full_map.find("X", full_map.find("X") + 1)
                raise ValueError(
                    f"{path}: jumlah simbol 'X' harus tepat satu; "
                    f"kemunculan berlebih di baris "
                    f"{extra_index // row_length + 1}, "
                    f"kolom {extra_index % row_length + 1}."
                )
            raise ValueError(
                f"{path}: simbol 'X' tidak ditemukan pada seluruh peta; "
                "harus tepat satu."
            )

        if ring_count < 1:
            raise ValueError(
                f"{path}: minimal satu ring wajib tersedia "
                "(simbol 'o')."
            )

        self.tiles = []
        self.objects = []
        self.total_rings = ring_count

        for row_index, row in enumerate(rows):
            for col_index, symbol in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if symbol == "#":
                    self.tiles.append(Tile(x, y))
                elif symbol == "^":
                    self.objects.append(Spike(x, y))
                elif symbol == "o":
                    self.objects.append(Ring(x, y))
                elif symbol == "C":
                    self.objects.append(Checkpoint(x, y))
                elif symbol == "E":
                    self.objects.append(Enemy(x, y))
                elif symbol == "F":
                    self.objects.append(FlyingEnemy(x, y))
                elif symbol == "J":
                    self.objects.append(PowerUp(x, y, "jump"))
                elif symbol == "L":
                    self.objects.append(PowerUp(x, y, "life"))
                elif symbol == "X":
                    self.objects.append(ExitDoor(x, y))
                elif symbol == "B":
                    self.ball_start = (x, y)

        # 8. Simpan ukuran peta dalam piksel
        self.width = row_length * TILE_SIZE
        self.height = len(rows) * TILE_SIZE

    def update(self, dt: float) -> None:
        """Update semua objek yang active."""
        for game_object in self.objects:
            if game_object.active:
                game_object.update(dt)

    def draw(self, surface: pygame.Surface, camera: "Camera") -> None:
        """Gambar tiles lalu objects."""
        for tile in self.tiles:
            tile.draw(surface, camera)

        for game_object in self.objects:
            game_object.draw(surface, camera)

    def is_complete(self, ball: "Ball") -> bool:
        """True kalau ball.reached_exit dan ball.rings_collected >= self.total_rings."""
        return ball.reached_exit and ball.rings_collected >= self.total_rings


def get_level_files() -> list[str]:
    """Semua game/level/maps/level_*.txt, diurutkan nama."""
    maps_directory = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "maps",
    )
    level_files = glob.glob(os.path.join(maps_directory, "level_*.txt"))
    return sorted(level_files, key=os.path.basename)
