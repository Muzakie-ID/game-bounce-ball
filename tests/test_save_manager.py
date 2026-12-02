"""Test SaveManager (PRD §9.7)."""
from game.ui import SaveManager


def test_file_tidak_ada(tmp_path):
    """File tidak ada -> high score 0."""
    save = SaveManager(str(tmp_path / "save.json"))
    assert save.load() == {"high_score": 0}
    assert save.get_high_score() == 0


def test_file_rusak(tmp_path):
    """File rusak -> high score 0, tidak error."""
    path = tmp_path / "save.json"
    path.write_text("ini bukan json", encoding="utf-8")
    assert SaveManager(str(path)).get_high_score() == 0


def test_update_high_score(tmp_path):
    """Rekor baru disimpan; skor lebih kecil tidak menimpa."""
    path = str(tmp_path / "save.json")
    save = SaveManager(path)
    assert save.update_high_score(500) is True
    assert save.update_high_score(300) is False
    assert save.update_high_score(500) is False
    # Dibaca lagi lewat objek baru, seperti setelah game ditutup dan dibuka lagi.
    assert SaveManager(path).get_high_score() == 500
