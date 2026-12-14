import pytest

from todo import tasks


@pytest.fixture
def db(tmp_path):
    return tmp_path / "data.json"


def test_add_returns_incremental_id(db):
    assert tasks.add("a", db) == 1
    assert tasks.add("b", db) == 2


def test_add_persists_task(db):
    tasks.add("写周报", db)
    assert tasks.list_all(db) == [
        {"id": 1, "title": "写周报", "done": False, "due": None}
    ]


def test_complete_marks_done(db):
    tasks.add("a", db)
    assert tasks.complete(1, db) is True
    assert tasks.list_all(db)[0]["done"] is True


def test_complete_missing_returns_false(db):
    assert tasks.complete(999, db) is False


def test_remove_deletes_task(db):
    tasks.add("a", db)
    tasks.add("b", db)
    assert tasks.remove(1, db) is True
    assert [t["id"] for t in tasks.list_all(db)] == [2]


def test_remove_missing_returns_false(db):
    assert tasks.remove(999, db) is False


def test_add_with_due(db):
    tid = tasks.add("写周报", path=db, due="2026-12-20")
    item = tasks.list_all(path=db)[0]
    assert item["id"] == tid
    assert item["due"] == "2026-12-20"


def test_add_without_due_is_none(db):
    tasks.add("买菜", path=db)
    assert tasks.list_all(path=db)[0]["due"] is None


def test_edit_title(db):
    tasks.add("旧标题", db)
    assert tasks.edit(1, path=db, title="新标题") is True
    assert tasks.list_all(db)[0]["title"] == "新标题"


def test_edit_due(db):
    tasks.add("写周报", db)
    assert tasks.edit(1, path=db, due="2026-12-25") is True
    assert tasks.list_all(db)[0]["due"] == "2026-12-25"


def test_edit_missing_returns_false(db):
    assert tasks.edit(99, path=db, title="x") is False


def test_edit_keeps_other_fields(db):
    tasks.add("写周报", db, due="2026-12-20")
    tasks.complete(1, db)
    tasks.edit(1, path=db, title="改标题")
    t = tasks.list_all(db)[0]
    assert t["done"] is True
    assert t["due"] == "2026-12-20"


def test_add_invalid_due_raises(db):
    with pytest.raises(ValueError):
        tasks.add("写周报", db, due="明天")


def test_add_invalid_due_format_raises(db):
    with pytest.raises(ValueError):
        tasks.add("写周报", db, due="2026/12/20")


def test_add_invalid_month_raises(db):
    with pytest.raises(ValueError):
        tasks.add("写周报", db, due="2026-13-01")


def test_edit_invalid_due_raises(db):
    tasks.add("写周报", db)
    with pytest.raises(ValueError):
        tasks.edit(1, path=db, due="下周五")


def test_valid_due_still_works(db):
    tasks.add("写周报", db, due="2026-12-20")
    assert tasks.list_all(db)[0]["due"] == "2026-12-20"
