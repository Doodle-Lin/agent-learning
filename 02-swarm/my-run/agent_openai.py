"""Pure OpenAI SDK version - handwritten minimal agent loop."""
from __future__ import annotations

import json
import os
from pathlib import Path

from openai import OpenAI
from tools import list_dir, read_file, list_files_by_ext


HERE = Path(__file__).parent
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
    "?????????????????????????????"
    "???????????????????????????????????????"
)


def load_config() -> dict:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    env_name = cfg.get("api_key_env", "OPENAI_API_KEY")
    cfg["api_key"] = os.environ.get(env_name) or cfg.get("api_key", "")
    return cfg


def run_agent(client, model, user_msg, max_steps=8):
    """Handwritten minimal agent loop: think -> act -> observe -> rethink."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ]

    for step in range(1, max_steps + 1):
        print(f"  [step {step}] ???...")
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:
            print(f"  [step {step}] ???????????")
            return msg.content or "(???)"

        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            print(f"  [step {step}] ????: {name}({args})")
            fn = TOOLS.get(name)
            result = fn(**args) if fn else f"????: {name}"
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result),
            })

    return f"(?????? {max_steps}????)"


def main() -> None:
    cfg = load_config()
    if not cfg["api_key"]:
        raise SystemExit(f"??? API key???????? {cfg.get('api_key_env')}")

    client = OpenAI(api_key=cfg["api_key"], base_url=cfg["base_url"])

    demo_queries = [
        "?? E:\\workspace\\agent-learning ??? exercises.md ??",
        "?? E:\\workspace\\agent-learning\\01-concepts\\exercises.md ????????????????",
    ]

    print("=" * 60)
    print(f"? OpenAI SDK ? | model={cfg['model']} | ????")
    print("=" * 60)

    for q in demo_queries:
        print(f"\n??> {q}")
        answer = run_agent(client, cfg["model"], q)
        print(f"??> {answer}")

    print("\n" + "=" * 60)
    print("??????? agent.py(Swarm) ????(??)????????")
    print("=" * 60)


if __name__ == "__main__":
    main()
