"""命令行入口。"""
import argparse
from datetime import date

from . import tasks


def main():
    parser = argparse.ArgumentParser(prog="todo", description="待办清单命令行工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="添加任务")
    p_add.add_argument("title", help="任务标题")
    p_add.add_argument("--due", help="截止日期 YYYY-MM-DD")

    sub.add_parser("list", help="列出全部任务")

    p_done = sub.add_parser("complete", help="标记任务完成")
    p_done.add_argument("id", type=int)

    p_rm = sub.add_parser("remove", help="删除任务")
    p_rm.add_argument("id", type=int)

    args = parser.parse_args()

    if args.cmd == "add":
        tid = tasks.add(args.title, due=args.due)
        print(f"已添加 #{tid}: {args.title}")
    elif args.cmd == "list":
        items = tasks.list_all()
        if not items:
            print("（暂无任务）")
            return
        today = date.today().isoformat()
        for t in items:
            mark = "x" if t["done"] else " "
            due = t.get("due")
            suffix = f" (截止 {due})" if due else ""
            if due and not t["done"] and due < today:
                suffix += " [过期]"
            print(f"[{mark}] #{t['id']} {t['title']}{suffix}")
    elif args.cmd == "complete":
        ok = tasks.complete(args.id)
        print(f"已完成 #{args.id}" if ok else f"未找到任务 #{args.id}")
    elif args.cmd == "remove":
        ok = tasks.remove(args.id)
        print(f"已删除 #{args.id}" if ok else f"未找到任务 #{args.id}")


if __name__ == "__main__":
    main()
