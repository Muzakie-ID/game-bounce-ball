# Diagram UML Class — Bounce Ball

Diagram ini mengikuti kontrak **PRD §9 (v1.2)**. Jika PRD berubah, diagram ini diperbarui di PR yang sama atau segera setelahnya. Hanya atribut publik yang ditampilkan.

> Catatan notasi: `$` = atribut class (digaris bawah), `#95;#95;init#95;#95;` = cara Mermaid menampilkan `__init__`, `«property»` = `@property` (hanya-baca).

## Diagram Class

```mermaid
classDiagram
    direction TB

    class GameObject {
        +color: tuple[int, int, int]$
        +image_name: str | None$
        +rect: pygame.Rect
        +image: pygame.Surface | None
        +active: bool = True
        +#95;#95;init#95;#95;(x: float, y: float, w: int = TILE_SIZE, h: int = TILE_SIZE) None
        +update(dt: float) None
        +draw(surface: pygame.Surface, camera: Camera) None
        +on_collide(ball: Ball) None
    }

    class Ball {
        +color = COLOR_BALL$
        +image_name = "ball"$
        +x: float
        +y: float
        +vx: float = 0
        +vy: float = 0
        +on_ground: bool = False
        +lives: int = START_LIVES
        +score: int = 0
        +rings_collected: int = 0
        +spawn_point: tuple~float,float~
        +reached_exit: bool = False
        +jump_boost_timer: float = 0
        +is_dead: bool «property»
        +#95;#95;init#95;#95;(x: float, y: float) None
        +handle_input(keys) None
        +jump() None
        +update(dt: float) None
        +take_damage() None
        +respawn() None
        +set_checkpoint(x: float, y: float) None
        +collect_ring() None
        +add_score(points: int) None
        +add_life() None
        +apply_powerup(kind: str) None
        +reset_for_level(start: tuple~float,float~) None
        +emit(event_name: str) None
        +pop_events() list~str~
    }

    class Tile {
        +#95;#95;init#95;#95;(x, y)
    }

    class Spike {
        +#95;#95;init#95;#95;(x, y)
        +on_collide(ball: Ball) None
    }

    class Ring {
        +#95;#95;init#95;#95;(x, y)
        +on_collide(ball: Ball) None
    }

    class Checkpoint {
        +activated: bool = False
        +#95;#95;init#95;#95;(x, y)
        +on_collide(ball: Ball) None
    }

    class Enemy {
        +#95;#95;init#95;#95;(x, y, distance: float = ENEMY_DISTANCE, speed: float = ENEMY_SPEED)
        +update(dt: float) None
        +on_collide(ball: Ball) None
    }

    class FlyingEnemy {
        +#95;#95;init#95;#95;(x, y, distance: float = ENEMY_DISTANCE, speed: float = ENEMY_SPEED)
        +update(dt: float) None
    }

    class PowerUp {
        +kind: str
        +#95;#95;init#95;#95;(x, y, kind: str)
        +on_collide(ball: Ball) None
    }

    class ExitDoor {
        +#95;#95;init#95;#95;(x, y)
        +on_collide(ball: Ball) None
    }

    class Level {
        +tiles: list~Tile~
        +objects: list~GameObject~
        +ball_start: tuple~int,int~
        +total_rings: int
        +width: int
        +height: int
        +#95;#95;init#95;#95;(path: str) None
        +load(path: str) None
        +update(dt: float) None
        +draw(surface: pygame.Surface, camera: Camera) None
        +is_complete(ball: Ball) bool
    }

    class Camera {
        +offset_x: float = 0
        +offset_y: float = 0
        +#95;#95;init#95;#95;(level_width: int, level_height: int) None
        +update(target_rect: pygame.Rect) None
        +apply(rect: pygame.Rect) pygame.Rect
    }

    class MainMenu {
        +handle_event(event) str | None
        +draw(surface, high_score: int) None
    }

    class PauseMenu {
        +handle_event(event) str | None
        +draw(surface) None
    }

    class HUD {
        +draw(surface, ball: Ball, level_number: int, total_rings: int) None
    }

    class GameOverScreen {
        +handle_event(event) str | None
        +draw(surface, score: int, high_score: int) None
    }

    class WinScreen {
        +handle_event(event) str | None
        +draw(surface, score: int, high_score: int, new_record: bool) None
    }

    class AudioManager {
        +#95;#95;init#95;#95;(enabled: bool = True) None
        +play_sound(name: str) None
        +play_music(name: str = "music", loop: bool = True) None
        +stop_music() None
    }

    class SaveManager {
        +#95;#95;init#95;#95;(path: str = SAVE_FILE) None
        +load() dict
        +save(data: dict) None
        +get_high_score() int
        +update_high_score(score: int) bool
    }

    class Game {
        +#95;#95;init#95;#95;() None
        +run() None
    }

    %% Inheritance
    GameObject <|-- Ball
    GameObject <|-- Tile
    GameObject <|-- Spike
    GameObject <|-- Ring
    GameObject <|-- Checkpoint
    GameObject <|-- Enemy
    GameObject <|-- PowerUp
    GameObject <|-- ExitDoor
    Enemy <|-- FlyingEnemy

    %% Composition
    Game *-- Level
    Game *-- Ball
    Game *-- Camera
    Game *-- HUD
    Game *-- MainMenu
    Game *-- PauseMenu
    Game *-- GameOverScreen
    Game *-- WinScreen
    Game *-- AudioManager
    Game *-- SaveManager
    Level "1" *-- "0..*" GameObject
```

## Fungsi modul (bukan class)

Fungsi berikut ada di kontrak PRD §9 tetapi bukan class, jadi tidak digambar di diagram:

- `load_image(name: str, size: tuple[int, int]) -> pygame.Surface | None`
- `load_sound(name: str) -> pygame.mixer.Sound | None`
- `move_and_collide(ball: Ball, tiles: list[Tile], dt: float) -> None`
- `get_level_files() -> list[str]`

## Catatan

- **Polimorfisme:** `Spike`, `Ring`, `Checkpoint`, `Enemy`, `PowerUp`, dan `ExitDoor` meng-override `on_collide(ball)` dengan efek masing-masing (PRD §9.5). `Tile` memakai versi `GameObject` (tidak melakukan apa-apa), dan `FlyingEnemy` mewarisi `on_collide` dari `Enemy`.
- **Override `update()`:** `Enemy` mondar-mandir horizontal; `FlyingEnemy` meng-override lagi menjadi naik-turun.
- **Atribut internal tidak digambar.** `Game` hanya punya `__init__()` dan `run()` di kontrak; atribut seperti `state` atau `screen` adalah urusan dalam kelompok Core. Begitu juga cara `Enemy` menyimpan `distance` dan `speed`.
- **Tipe:** konstruktor objek (`Tile(x, y)`, dst.) memakai `x: float, y: float` seperti `GameObject`. `Level.ball_start` bertipe `tuple[int, int]` dan boleh dipakai sebagai `start` di `reset_for_level()`.
- **Ukuran bola:** `Ball` memakai ukuran default `GameObject` (`TILE_SIZE`).

## Riwayat

| Tanggal | Perubahan |
|---|---|
| 2026-11-28 | Versi pertama dari Tim Aset & Dokumen. Catatan mereka untuk Koordinator sudah dijawab di bagian Catatan; temuan `jump_boost_timer` masuk PRD v1.2 |
