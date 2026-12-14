from datetime import datetime
"""业务逻辑层。"""
from .storage import load, save



def _validate_due(due):
    if due is None:
        return
    try:
        datetime.strptime(due, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError(f"日期格式错误: {due!r}，应为 YYYY-MM-DD")

def add(title: str, path=None, due: str = None) -> int:
    _validate_due(due)
    tasks = load(path) if path else load()
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": new_id, "title": title, "done": False, "due": due})
    save(tasks, path) if path else save(tasks)
    return new_id


def remove(task_id: int, path=None) -> bool:
    tasks = load(path) if path else load()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        return False
    save(new_tasks, path) if path else save(new_tasks)
    return True


def complete(task_id: int, path=None) -> bool:
    tasks = load(path) if path else load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save(tasks, path) if path else save(tasks)
            return True
    return False


def list_all(path=None) -> list:
    return load(path) if path else load()


def edit(task_id: int, path=None, title: str = None, due: str = None) -> bool:
    _validate_due(due)
    tasks = load(path) if path else load()
    for t in tasks:
        if t["id"] == task_id:
            if title is not None:
                t["title"] = title
            if due is not None:
                t["due"] = due
            save(tasks, path) if path else save(tasks)
            return True
    return False
