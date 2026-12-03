#!/usr/bin/env python3
"""Add or remove the hname note in each agent's global instructions.

    python3 agent_notes.py install|uninstall <NOTE.md>

The note sits between herdr-names markers; only that block is touched. An agent
whose config folder doesn't exist is skipped. Each changed file is backed up
next to itself (*.bak-herdr-names-<time>).
"""
import os
import re
import shutil
import sys
import time

HOME = os.path.expanduser("~")
FILES = (
    ("Claude Code", os.path.join(HOME, ".claude", "CLAUDE.md")),
    ("Codex", os.path.join(HOME, ".codex", "AGENTS.md")),
    ("Antigravity", os.path.join(HOME, ".gemini", "GEMINI.md")),
)
START, END = "<!-- herdr-names -->", "<!-- /herdr-names -->"
BLOCK = re.compile(r"\n*" + re.escape(START) + r".*?" + re.escape(END) + r"\n*", re.S)
STAMP = time.strftime("%Y%m%d-%H%M%S")


def seam(match):
    whole = match.string
    return "" if match.start() == 0 or match.end() == len(whole) else "\n\n"


def apply(path, note, on):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = None
    base = BLOCK.sub(seam, text or "").rstrip("\n")
    new = (base + "\n\n" if base else "") + f"{START}\n## Herdr terminals by name\n\n{note.strip()}\n{END}\n" if on else (base + "\n" if base else "")
    if text == new or (text is None and not on):
        return "unchanged"
    if text is not None:
        shutil.copy2(path, f"{path}.bak-herdr-names-{STAMP}")
    if not new.strip() and text is not None and not on:
        os.remove(path)  # the file held only our note
        return "removed"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    return "ok"


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("install", "uninstall"):
        print(__doc__)
        sys.exit(2)
    on = sys.argv[1] == "install"
    with open(sys.argv[2], encoding="utf-8") as f:
        note = f.read()
    for name, path in FILES:
        if not os.path.isdir(os.path.dirname(path)):
            print(f"  {name:12} skipped (no {os.path.dirname(path).replace(HOME, '~')})")
            continue
        try:
            print(f"  {name:12} {apply(path, note, on)}  {path.replace(HOME, '~')}")
        except Exception as e:
            print(f"  {name:12} failed: {e}")


if __name__ == "__main__":
    main()
