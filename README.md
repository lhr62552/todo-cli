# todo-cli

<![Test>](https://github.com/lhr62552/todo-cli/actions/workflows/实际文件名.yml)

一个命令行待办事项管理工具，支持添加、查看、完成、删除任务，数据以 JSON 格式本地存储。

## 安装

需要 Python 3.11+

\`\`\`bash
pip install pytest
\`\`\`

## 使用

\`\`\`bash
python -m todo.cli add "写周报"
python -m todo.cli list
python -m todo.cli complete 1
python -m todo.cli remove 1
\`\`\`

## 运行测试

\`\`\`bash
python -m pytest tests/ -v
\`\`\`

## CI

项目使用 GitHub Actions 自动运行单元测试，每次 push 和 pull request 触发。
