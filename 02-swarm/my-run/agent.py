"""Agent 定义 + 主入口（配置化，支持自定义网关）。

通过 config.json 指定 provider / base_url / model，
Swarm 会走你公司的 OpenAI 兼容网关，无需 OpenAI 官方 key。
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from swarm import Agent, Swarm
from tools import list_dir, read_file, list_files_by_ext


HERE = Path(__file__).parent
CONFIG_PATH = HERE / "config.json"


def load_config() -> dict:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    # 优先从环境变量取 key，没有则回退到 config 里写死的值
    env_name = cfg.get("api_key_env", "OPENAI_API_KEY")
    cfg["api_key"] = os.environ.get(env_name) or cfg.get("api_key", "")
    return cfg


def build_agent(model: str) -> Agent:
    return Agent(
        name="文件管理助手",
        model=model,
        instructions=(
            "你是一个本地文件管理助手。用户用自然语言下达文件操作指令，"
            "你要通过调用工具来完成任务。\n"
            "规则：\n"
            "1. 需要目录信息就调 list_dir 或 list_files_by_ext。\n"
            "2. 需要文件内容就调 read_file。\n"
            "3. 拿到结果后直接回答用户，不要编造没查过的内容。\n"
            "4. 任务完成就停止调用工具，给出最终答复。"
        ),
        functions=[list_dir, read_file, list_files_by_ext],
    )


def run_once(client: Swarm, agent: Agent, message: str, debug: bool = False) -> None:
    print(f"\n用户> {message}")
    response = client.run(
        agent=agent,
        messages=[{"role": "user", "content": message}],
        debug=debug,
    )
    print(f"助手> {response.messages[-1]['content']}")


def main() -> None:
    cfg = load_config()
    if not cfg["api_key"]:
        raise SystemExit(
            f"未找到 API key。请设置环境变量 {cfg.get('api_key_env','OPENAI_API_KEY')}"
        )

    # 让 Swarm 的底层 OpenAI client 走自定义网关
    os.environ["OPENAI_API_KEY"] = cfg["api_key"]
    os.environ["OPENAI_BASE_URL"] = cfg["base_url"]

    client = Swarm()
    agent = build_agent(cfg["model"])

    demo_queries = [
        "列出 E:\\workspace\\agent-learning 下有哪些文件夹",
        "找出 E:\\workspace\\agent-learning 下所有 .md 文件",
        "读一下 E:\\workspace\\agent-learning\\README.md 的开头内容",
    ]

    print("=" * 60)
    print(f"文件管理 Agent 最小版 | model={cfg['model']} | base={cfg['base_url']}")
    print("=" * 60)

    debug = os.environ.get("DEBUG", "").lower() in ("1", "true", "yes")
    for q in demo_queries:
        run_once(client, agent, q, debug=debug)

    print("\n" + "=" * 60)
    print("演示结束。改 demo_queries 或改成交互式输入继续试。")
    print("=" * 60)


if __name__ == "__main__":
    main()
