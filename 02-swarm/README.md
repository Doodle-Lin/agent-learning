# Swarm 源码研读

> 仓库：https://github.com/openai/swarm
> 语言：Python · 定位：极简多 Agent 教学框架，核心仅数百行

---

## 为什么从 Swarm 开始

Swarm 是 OpenAI 官方出的"概念演示"框架，刻意做得极简——
没有 LangChain 那么多抽象层，loop、tool、handoff 全在你能一眼看穿的地方。
**它是理解 Agent 最小骨架的最佳起点。**

---

## 阅读顺序

1. `swarm/core.py` — 整个框架的心脏，先通读一遍
2. `swarm/types.py` — 看 Agent / Response 的数据结构
3. `examples/` — 跑几个 example 体会流程

## reading-guide.md 里有引导问题，逐个回答（建议边读边写答案）
