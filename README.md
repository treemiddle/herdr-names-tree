# herdr-names

Call your [Herdr](https://herdr.dev) agents by the names you gave them.

Rename a pane in Herdr (✎) and the name sticks, but `hc ls` and `herdr-app ls` don't show it: it lives in each machine's layout document, keyed by pane. So an agent asked to "ask review1 to check this" sometimes finds review1 and sometimes guesses. `hname` reads those documents, on this computer and every connected machine, and gives the address to use with `hc send`, `hc wait` and `hc read`. A one-line note in each agent's global instructions tells it to use `hname`.

## Install

Requires `hc` (herdr-core) and `python3`.

```sh
git clone --depth 1 https://github.com/treemiddle/herdr-names && herdr-names/install.sh
```

It copies `hname` to `~/.local/bin` and adds the note (`NOTE.md`) between `<!-- herdr-names -->` markers to the agents you have:

| Agent | File |
| --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |
| Antigravity | `~/.gemini/GEMINI.md` |

A file that exists is backed up first (`*.bak-herdr-names-<time>`). Running it again updates both. Agents already running read the note when restarted.

## Use

```sh
hname              # every named terminal: name, address, where, program
hname --all        # every terminal, named or not
hname review1      # t4d
hname android auto # several match: listed, exit code 2
```

`hname <name>` matches, ignoring case, a pane name first, then a space or tab name that holds one agent, then part of a pane name. One match prints its address; several are listed with exit code 2; none lists the named ones with exit code 1.

Then, in words, to any agent: "review1한테 이거 확인해 달라고 해", "ask sub2 what it found".

## Uninstall

```sh
herdr-names/uninstall.sh
```

Removes `~/.local/bin/hname` and the note block; a file that held only the note is removed.

## How it works

Each machine's herdr-core keeps the app's layout as the document `herdr-app` (spaces, tabs, and panes with `title` and `terminal`). `hname` reads it with `doc.get` through `hc connect`, for this computer and each connected machine from `hc ls`, and keeps terminals that are still live. It changes nothing.

A sandboxed agent (Codex by default) can't reach herdr-core: `hname` then reads this computer's saved layout (`~/.local/state/herdr-core/default/docs.json`) instead, without other machines, and `hc send` needs the agent's approval to run outside its sandbox.

Works with or without [herdr-spaces-tree](https://github.com/treemiddle/herdr-spaces-tree): naming a pane is Herdr's own.
