#!/bin/sh
# Remove hname and the note install.sh added; nothing else is touched.
set -e
here=$(cd "$(dirname "$0")" && pwd)
rm -f "$HOME/.local/bin/hname"
echo "  hname        removed"
python3 "$here/scripts/agent_notes.py" uninstall "$here/NOTE.md"
