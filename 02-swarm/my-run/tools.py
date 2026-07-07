"""文件管理工具集 —— Agent 的手脚。

每个工具就是一个普通 Python 函数 + 清晰的 docstring。
Swarm 会把 docstring + 类型注解转成 LLM 能调用的 schema。
"""
from __future__ import annotations

import os
from pathlib import Path


def list_dir(path: str) -> str:
    """列出指定目录下的文件和子目录（仅一层）。

    当用户想知道"某个目录里有什么"时调用。
    返回每行一项：目录以 / 结尾，文件直接是名字。

    Args:
        path: 要列出的目录绝对或相对路径，例如 "E:\\workspace\\agent-learning"
    """
    p = Path(path)
    if not p.exists():
        return f"错误：路径不存在 -> {path}"
    if not p.is_dir():
        return f"错误：不是目录 -> {path}"

    rows = []
    for item in sorted(p.iterdir(), key=lambda x: (x.is_file(), x.name.lower())):
        name = item.name + ("/" if item.is_dir() else "")
        rows.append(name)
    return "\n".join(rows) if rows else "(空目录)"


def read_file(path: str, max_chars: int = 4000) -> str:
    """读取一个文本文件的内容。

    当用户想看文件内容、做汇总或提取信息时调用。
    为防止撑爆上下文，默认截断到前 max_chars 字符。

    Args:
        path: 文件路径
        max_chars: 最多返回的字符数，超出会截断并提示
    """
    p = Path(path)
    if not p.exists():
        return f"错误：文件不存在 -> {path}"
    if not p.is_file():
        return f"错误：不是文件 -> {path}"
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return f"错误：读取失败 -> {e}"

    if len(text) > max_chars:
        text = text[:max_chars] + f"\n...[已截断，共 {len(text)} 字符，仅显示前 {max_chars}]"
    return text


def list_files_by_ext(path: str, ext: str) -> str:
    """递归列出目录下所有指定扩展名的文件。

    适合"找出 X 目录里所有 .md 文件"这类任务。

    Args:
        path: 要搜索的根目录
        ext: 扩展名，带不带点都行，例如 ".md" 或 "md"
    """
    ext = ext if ext.startswith(".") else "." + ext
    p = Path(path)
    if not p.exists():
        return f"错误：路径不存在 -> {path}"

    matches = sorted(p.rglob(f"*{ext}"), key=lambda x: str(x).lower())
    if not matches:
        return f"没有找到 *{ext} 文件"
    return "\n".join(str(m) for m in matches)
