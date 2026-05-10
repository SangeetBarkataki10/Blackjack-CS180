import pytest
from src.storage.storage import save  # Assuming the function is in src/storage/storage.py

def test_save_happy_path(tmp_path):
    # Happy path: valid data, new path -> "success"
    game_data = {"player": "Alice", "score": 21}  # Assuming required fields
    result = save(str(tmp_path / "new_game.json"), game_data)
    assert result == "success"

def test_save_duplicate_path(tmp_path):
    # Duplicate path: path already exists -> "exists"
    game_data = {"player": "Bob", "score": 20}
    target_path = tmp_path / "existing_game.json"
    # First save to create the file
    save(str(target_path), game_data)
    # Second save to same path
    result = save(str(target_path), game_data)
    assert result == "exists"

def test_save_missing_fields(tmp_path):
    # Missing fields: incomplete data -> "error"
    game_data = {"player": "Charlie"}  # Missing score
    result = save(str(tmp_path / "invalid_game.json"), game_data)
    assert result == "error"