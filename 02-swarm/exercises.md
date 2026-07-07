# Swarm 练习与实战衔接

> 读完 reading-guide 后做这些练习。目标是把 Swarm 和贯穿任务接起来。

---

## 练习 1：跑通最小 Agent（30 分钟）
- [ ] clone Swarm，装好依赖
- [ ] 跑一个官方 example，确认能正常 tool call
- [ ] 在循环处加 print，打印每轮的 thought / tool_call / result，确认你看清了 loop

## 练习 2：给 Swarm 加一个真工具（45 分钟）
实现 `list_dir(path)` 工具，让 Agent 能列出指定目录的文件。
- 提示：照着官方 example 的工具写法，docstring 写清楚
- 验证：问 Agent "列出 E:\workspace\agent-learning 下有哪些文件夹"

## 练习 3：接上贯穿任务（1 小时）⭐ 核心
用 Swarm 做出贯穿任务的**最小版**：
> Agent 能接收"列出 X 目录下所有 .md 文件"并返回文件名列表。

要求：
- [ ] 至少 2 个工具：`list_dir` + `read_file`（或 `filter_by_ext`）
- [ ] 跑通一次多轮调用（list → 过滤 → 回答）
- [ ] 把跑通的代码存到 `02-swarm/my-run/` 下

> 这个最小版是你阶段 4「亲手造」的起点，别跳过。

## 练习 4：观察与思考
跑完后回答（写进 `notes/`）：
- Agent 这次任务跑了几轮？每轮分别用了什么工具？
- 有没有哪轮它的决策让你意外？为什么？
- 如果目录有 10000 个文件，现在的实现会出什么问题？（引出阶段 3 的工程化）

---

## 完成标志
- [ ] Swarm 最小 Agent 跑通
- [ ] 贯穿任务最小版能列出 .md 文件
- [ ] 代码存档 + 一篇观察笔记
