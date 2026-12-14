import json
from pathlib import Path

from todo.storage import load, save


def test_load_missing_file(tmp_path):
    assert load(tmp_path / "nope.json") == []


def test_load_corrupted_json(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{not json", encoding="utf-8")
    assert load(p) == []


def test_load_top_level_dict(tmp_path):
    p = tmp_path / "dict.json"
    p.write_text('{"a": 1}', encoding="utf-8")
    assert load(p) == []


def test_save_and_load_roundtrip(tmp_path):
    p = tmp_path / "data.json"
    data = [{"id": 1, "title": "写周报", "done": False}]
    save(data, p)
    assert load(p) == data


def test_save_creates_valid_json(tmp_path):
    p = tmp_path / "data.json"
    save([{"id": 1, "title": "中文任务", "done": True}], p)
    raw = json.loads(p.read_text(encoding="utf-8"))
    assert raw[0]["title"] == "中文任务"
