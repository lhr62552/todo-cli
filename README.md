# todo-cli

[![Test](https://img.shields.io/github/actions/workflow/status/lhr62552/todo-cli/test.yml)](https://github.com/lhr62552/todo-cli/actions/workflows/test.yml)

一个命令行待办事项管理工具，支持添加、查看、完成、删除任务，数据以 JSON 格式本地存储。

## 安装

需要 Python 3.11+

```bash
pip install pytest
```

## 使用

```bash
python -m todo.cli add "写周报"
python -m todo.cli list
python -m todo.cli complete 1
python -m todo.cli remove 1
```

## 运行测试

```bash
python -m pytest tests/ -v
```

## 筛选任务

`list` 支持两个筛选参数，可单独使用，也可叠加。

### 按状态筛选

- `--status todo` 只看未完成
- `--status done` 只看已完成
- `--status all` 全部（默认值）

`--status` 只接受以上三个值，传入其他值会报错退出。

### 只看过期任务

`--overdue` 只显示已过期任务，可与 `--status` 叠加使用。

### 过期判定规则

`--overdue` 的语义是「未完成且已过期」：截止日期早于今天才算过期，
当天到期不算过期，无截止日期的任务不算过期，已完成的任务不参与过期判定。

> 注意：由于已完成任务不参与过期判定，`--status done --overdue` 结果恒为空。
> 这是预期行为，不是 bug。
