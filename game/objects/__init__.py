"""Objek & Rintangan: semua objek di dalam level."""
from game.objects.tile import Tile
from game.objects.spike import Spike
from game.objects.ring import Ring
from game.objects.checkpoint import Checkpoint
from game.objects.enemy import Enemy, FlyingEnemy
from game.objects.powerup import PowerUp
from game.objects.exit_door import ExitDoor

__all__ = ["Tile", "Spike", "Ring", "Checkpoint", "Enemy", "FlyingEnemy", "PowerUp", "ExitDoor"]
