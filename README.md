# todo-cli

一个命令行待办清单工具，用 AI 协作开发完成。

## 安装

    pip install pytest

## 使用

    python -m todo.cli add "写周报"
    python -m todo.cli list
    python -m todo.cli complete 1
    python -m todo.cli remove 1

## 项目结构

    todo/
      storage.py    # JSON 存储层
      tasks.py      # 业务逻辑层
      cli.py        # 命令行入口
    tests/
      test_storage.py
      test_tasks.py

## 测试

    python -m pytest tests/ -v

11 个测试用例，覆盖存储层异常场景和业务层增删改查。

## 开发过程

见 PROCESS.md
