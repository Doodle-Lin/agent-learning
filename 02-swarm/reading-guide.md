# Swarm 源码阅读引导

> 边读边回答，答案直接写在每个问题下面。读完这份，你就掌握了最小 Agent 的内部结构。

---

## A. 找到循环

1. `run()` 函数（通常在 core.py）里，while 循环的退出条件是什么？
   - 答：
2. 每一轮循环做了哪几件事？（按顺序列出）
   - 答：
3. `max_iterations` 在哪里？默认值是多少？为什么需要它？
   - 答：

## B. 理解工具调用

4. Swarm 怎么把一个 Python 函数变成 LLM 能调用的工具？（看 function_to_json）
   - 答：
5. 工具执行后的结果，是怎么"喂回"给 LLM 的？放在 message 的什么角色里？
   - 答：
6. 如果工具抛异常，Swarm 怎么处理？会把错误给 LLM 吗？
   - 答：

## C. handoff 机制（Swarm 的特色）

7. 什么是 handoff？它和普通工具调用有什么不同？
   - 答：
8. handoff 之后，context（变量 `context`）是怎么传递给下一个 Agent 的？
   - 答：
9. 为什么需要 handoff？直接在一个 Agent 里干完不行吗？
   - 答：

## D. 动手验证

10. 跑一个 example，在循环里加 print，打印每轮的 thought / tool_call / result
    - 观察记录：
11. 把某个工具的 docstring 改模糊，看 LLM 还会不会正确选用它
    - 现象：
12. 写一个会触发 handoff 的例子，观察 Agent 是怎么切换的
    - 观察：
