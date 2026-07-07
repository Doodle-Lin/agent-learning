# 依赖与运行说明

## 1. 装 Python 包

```bash
pip install git+https://github.com/openai/swarm
```

Swarm 还需要 OpenAI 的 API key：
```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "sk-..."
```

## 2. 运行演示

```bash
cd E:\workspace\agent-learning\02-swarm\my-run
python agent.py
```

会跑 3 个贯穿任务：列目录、找 .md、读文件。

## 3. 看循环细节（debug）

```bash
$env:DEBUG = "1"
python agent.py
```

debug 模式下 Swarm 会打印每轮的思考与工具调用，对照 `reading-guide.md` 的引导问题观察。

## 文件说明

- `tools.py` —— 三个工具：list_dir / read_file / list_files_by_ext
- `agent.py` —— Agent 定义 + 演示入口

## 常见问题

- **没有 OPENAI_API_KEY**：Swarm 默认用 OpenAI，没 key 跑不了。可换支持 OpenAI 兼容接口的本地模型。
- **路径反斜杠**：Windows 路径在字符串里要么写双反斜杠，要么用 r-string。示例里用了双反斜杠。
