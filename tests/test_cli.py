"""CLI 层测试：验证 list 的 --status / --overdue 参数传递与输出"""
import io
import sys
from contextlib import redirect_stdout

import pytest

from todo import cli, storage, tasks


@pytest.fixture
def db(tmp_path, monkeypatch):
    """把存储读写强制指向临时文件，避免污染真实 data.json"""
    path = tmp_path / "data.json"

    real_load, real_save = storage.load, storage.save

    def load_override(p=None):
        return real_load(path)

    def save_override(data, p=None):
        return real_save(data, path)

    monkeypatch.setattr(storage, "load", load_override)
    monkeypatch.setattr(storage, "save", save_override)
    # tasks.py 若是 from storage import load/save，需一并替换
    for name in ("load", "save"):
        if hasattr(tasks, name):
            monkeypatch.setattr(tasks, name,
                                load_override if name == "load" else save_override)
    return path


def _run(*argv):
    """执行 CLI 并捕获标准输出"""
    buf = io.StringIO()
    old = sys.argv
    sys.argv = ["todo", *argv]
    try:
        with redirect_stdout(buf):
            cli.main()
    finally:
        sys.argv = old
    return buf.getvalue()


def test_list_default_shows_all(db):
    tasks.add("写周报", db)
    tasks.add("买牛奶", db)
    out = _run("list")
    assert "写周报" in out
    assert "买牛奶" in out


def test_list_status_done(db):
    tid = tasks.add("写周报", db)
    tasks.add("买牛奶", db)
    tasks.complete(tid, db)
    out = _run("list", "--status", "done")
    assert "写周报" in out
    assert "买牛奶" not in out


def test_list_status_todo(db):
    tid = tasks.add("写周报", db)
    tasks.add("买牛奶", db)
    tasks.complete(tid, db)
    out = _run("list", "--status", "todo")
    assert "买牛奶" in out
    assert "写周报" not in out


def test_list_overdue(db):
    tasks.add("过期任务", db, due="2020-01-01")
    tasks.add("正常任务", db, due="2999-01-01")
    out = _run("list", "--overdue")
    assert "过期任务" in out
    assert "正常任务" not in out


def test_list_overdue_empty(db):
    tasks.add("正常任务", db, due="2999-01-01")
    out = _run("list", "--overdue")
    assert "正常任务" not in out


def test_list_status_overdue_combined(db):
    """--status done 与 --overdue 互斥：overdue 只含未完成任务，组合结果为空"""
    tid = tasks.add("已完成过期", db, due="2020-01-01")
    tasks.complete(tid, db)
    tasks.add("未完成过期", db, due="2020-01-01")
    out = _run("list", "--status", "done", "--overdue")
    assert "暂无任务" in out


def test_overdue_excludes_done_tasks(db):
    """--overdue 只返回未完成且已过期的任务"""
    tid = tasks.add("已完成过期", db, due="2020-01-01")
    tasks.complete(tid, db)
    tasks.add("未完成过期", db, due="2020-01-01")
    tasks.add("未完成未过期", db, due="2999-01-01")
    out = _run("list", "--overdue")
    assert "未完成过期" in out
    assert "已完成过期" not in out
    assert "未完成未过期" not in out
