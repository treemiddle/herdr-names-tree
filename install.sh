#!/bin/sh
# Install hname into ~/.local/bin and tell Claude Code, Codex and Antigravity about it.
set -e
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$HOME/.local/bin"
cp "$here/hname" "$HOME/.local/bin/hname"
chmod +x "$HOME/.local/bin/hname"
echo "  hname        -> ~/.local/bin/hname"
python3 "$here/scripts/agent_notes.py" install "$here/NOTE.md"
