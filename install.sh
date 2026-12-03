#!/bin/sh
# Install hname into ~/.local/bin and tell Claude Code, Codex and Antigravity about it.
set -e
here=$(cd "$(dirname "$0")" && pwd)
if ! command -v python3 >/dev/null 2>&1; then
  echo "  warning: python3 not found; hname and this installer need it" >&2
fi
if ! command -v hc >/dev/null 2>&1 && [ ! -x "$HOME/.local/bin/hc" ]; then
  echo "  warning: hc (herdr-core) not found; hname needs it" >&2
fi
mkdir -p "$HOME/.local/bin"
cp "$here/hname" "$HOME/.local/bin/hname"
chmod +x "$HOME/.local/bin/hname"
echo "  hname        -> ~/.local/bin/hname"
case ":$PATH:" in
  *":$HOME/.local/bin:"*) ;;
  *) echo "  warning: ~/.local/bin is not on PATH; add it so agents can run hname" >&2 ;;
esac
python3 "$here/scripts/agent_notes.py" install "$here/NOTE.md"
