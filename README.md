[![CI](https://github.com/lhr62552/todo-cli/actions/workflows/test.yml/badge.svg)](https://github.com/lhr62552/todo-cli/actions/workflows/test.yml)

# todo-cli

一个命令行待办清单工具，用 AI 协作开发完成。

## 安装

    pip install pytest

## 使用

    python -m todo.cli add "写周报"
    python -m todo.cli list
    python -m todo.cli done 1

## 运行测试

    python -m pytest tests/ -v
