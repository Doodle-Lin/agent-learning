# -*- coding: utf-8 -*-
"""交互式 Agent —— 练习 B 答案。

支持多轮对话：输入问题，Agent 循环执行；输入 exit 退出。
基于 agent_openai.py 的手写循环，复用 config.json 和 tools.py。
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

# 确保能 import 同目录的 tools
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from openai import OpenAI
from tools import list_dir, read_file, list_files_by_ext


CONFIG_PATH = HERE / "config.json"

TOOLS = {
    "list_dir": list_dir,
    "read_file": read_file,
    "list_files_by_ext": list_files_by_ext,
}

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "list_dir",
            "description": "List files and subdirs under a directory (one level).",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string", "description": "directory path"}},
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file content, truncate if too long.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "file path"},
                    "max_chars": {"type": "integer", "description": "max chars to return", "default": 4000},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_files_by_ext",
            "description": "Recursively list all files with a given extension.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "root directory"},
                    "ext": {"type": "string", "description": "extension like .md"},
                },
                "required": ["path", "ext"],
            },
        },
    },
]

SYSTEM_PROMPT = (
    "你是一个本地文件管理助手。用户用自然语言下达文件操作指令，"
    "你要通过调用工具来完成任务。建议使用绝对路径。"
    "拿到结果后直接回答，不要编造，完成后停止调用工具。"
)


def load_config() -> dict:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    env_name = cfg.get("api_key_env", "OPENAI_API_KEY")
    cfg["api_key"] = os.environ.get(env_name) or cfg.get("api_key", "")
    return cfg


def run_agent(client, model, messages, max_steps=8):
    """手写 Agent 循环。messages 是多轮历史，会在循环中不断追加。"""
    for step in range(1, max_steps + 1):
        print(f"  [step {step}] 思考中...")
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:
            print(f"  [step {step}] 完成。")
            return msg.content or "(空回复)"

        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            print(f"  [step {step}] 调用工具: {name}({args})")
            fn = TOOLS.get(name)
            result = fn(**args) if fn else f"未知工具: {name}"
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result),
            })

    return f"(达到最大步数 {max_steps}，未完成)"


def main() -> None:
    cfg = load_config()
    if not cfg["api_key"]:
        raise SystemExit(f"未找到 API key，请设置环境变量 {cfg.get('api_key_env')}")

    client = OpenAI(api_key=cfg["api_key"], base_url=cfg["base_url"])

    # 多轮对话共享同一份历史 —— 这是“记忆”的体现
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("=" * 60)
    print(f"交互式文件管理 Agent | model={cfg['model']}")
    print("输入 exit 退出。试试：列出某目录 / 找 .md 文件 / 读文件")
    print("=" * 60)

    while True:
        try:
            user = input("\n你> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见！")
            break
        if not user:
            continue
        if user.lower() in ("exit", "quit", "q"):
            print("再见！")
            break

        messages.append({"role": "user", "content": user})
        answer = run_agent(client, cfg["model"], messages)
        print(f"\n助手> {answer}")


if __name__ == "__main__":
    main()