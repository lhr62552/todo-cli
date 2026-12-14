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


def list_all(path=None, status="all", overdue=False):
    """
    status: "todo" | "done" | "all"
    overdue: True 只看过期且未完成的
    """
    tasks = load(path) if path else load()
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")

    result = []
    for t in tasks:
        if status == "todo" and t["done"]:
            continue
        if status == "done" and not t["done"]:
            continue
        if overdue:
            if t["done"]:
                continue
            if not t.get("due"):
                continue
            if t["due"] >= today:
                continue
        result.append(t)
    return result


def done(task_id: int, path=None) -> bool:
    """标记任务为已完成（complete 的别名）"""
    return complete(task_id, path)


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
