# 参考资料

> 按类别整理，持续补充。读过的记得在后面标注 ✅ 和日期。

---

## 官方 / 权威

- [OpenAI Swarm](https://github.com/openai/swarm) — 极简教学框架
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — 必读，讲设计哲学
- [OpenAI: A practical guide to building agents](https://platform.openai.com/docs/guides/agents) — 官方实践指南
- [AutoGen](https://github.com/microsoft/autogen) — 微软多 Agent 框架

## 框架对比

| 框架 | 语言 | 特点 | 适合学什么 |
|------|------|------|-----------|
| Swarm | Python | 极简，概念演示 | 最小 loop / handoff |
| opencode | Go | 真实产品 | 工程化、权限、沙箱 |
| Codex CLI | TS | 真实产品 | 同上，TS 实现 |
| Pydantic AI | Python | 类型安全、依赖注入 | 结构化设计 |
| CrewAI | Python | 多 Agent 角色 | 编排模式 |
| LangGraph | Python | 状态图 | 复杂流程控制 |
| AutoGen | Python | 对话式多 Agent | 协作模式 |

## 论文 / 文章

- ReAct: Synergizing Reasoning and Acting — ReAct 范式出处
- Reflexion: Language Agents with Verbal Reinforcement Learning — 反思机制
- Plan-and-Solve Prompting — 规划范式

## 视频 / 教程

- Anthropic Cookbook — https://github.com/anthropics/anthropic-cookbook
  内含"几十行代码写一个 Agent"的手把手教程

## 动手实验

- 用 10 行 + 一个工具做出能回答天气的 Agent
- 在 Swarm 上改一个工具描述，观察 LLM 选用行为变化
