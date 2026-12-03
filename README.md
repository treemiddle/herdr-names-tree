# herdr-names-tree

Call your [Herdr](https://herdr.dev) agents by the names you gave them.

Rename a pane in Herdr (✎) and the name sticks, but `hc ls` and `herdr-app ls` don't show it: it lives in each machine's layout document, keyed by pane. So an agent asked to "ask review1 to check this" sometimes finds review1 and sometimes guesses. `hname` reads those documents, on this computer and every connected machine, and gives the address to use with `hc send`, `hc wait` and `hc read`. A one-line note in each agent's global instructions tells it to use `hname`.

## See it

A pane named `coupon` (an agent in a sample project), found by name, asked a question and read back:

![hname finds the agent named coupon, hc sends it a question and reads its answer](docs/media/hname.png)

The last line (`exit 1 (no such name; ...)`) is an annotation added to the screenshot, not output.

## Install

Requires:

- macOS or Linux
- Python 3.7+
- a recent [herdr-core](https://herdr.dev) with `hc` on `PATH` or in `~/.local/bin`

```sh
git clone --depth 1 https://github.com/treemiddle/herdr-names-tree && herdr-names-tree/install.sh
```

It copies `hname` to `~/.local/bin` (and warns if that folder isn't on `PATH`, or if `python3` or `hc` is missing) and adds the note (`NOTE.md`) between `<!-- herdr-names -->` and `<!-- /herdr-names -->` markers to each agent's global instructions:

| Agent | File |
| --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |
| Antigravity | `~/.gemini/GEMINI.md` |

- An agent whose folder (`~/.claude`, `~/.codex`, `~/.gemini`) is missing is skipped.
- If the folder exists but the file doesn't, the file is created with just the note.
- A file that exists is backed up next to itself (`*.bak-herdr-names-<time>`) before it is changed; the rest of the file is left as it is.
- Running it again replaces the block with the current note; a file whose note is already current is left alone, without a new backup.

Agents already running read the note when restarted. The markers keep the repo's earlier name, `herdr-names`, so a block from an earlier install is recognized and replaced, not added twice.

## Use

```sh
hname              # every named terminal: name, address, where, program
hname --all        # every terminal, named or not
hname review1      # t4d
hname android auto # several match: listed, exit code 2
```

`hname <name>` tries, ignoring case, a pane name first, then the agents in a space of that name, then the agents in a tab of that name, then part of a pane name. The first step that finds anything decides: one match prints its address; several are listed with exit code 2, without moving on to the next step; none at any step lists the named ones (or says no named panes were found) with exit code 1. Without `hc` it says so and exits 1.

Then, in words, to any agent: "ask review1 to check this", "ask sub2 what it found".

## Uninstall

```sh
herdr-names-tree/uninstall.sh
```

Removes `~/.local/bin/hname` and the note block, leaving the paragraphs around it as they were. Each changed file is backed up first (`*.bak-herdr-names-<time>`); a file that held only the note is removed, its backup kept.

## How it works

Each machine's herdr-core keeps the app's layout as the document `herdr-app` (spaces, tabs, and panes with `title` and `terminal`). `hname` reads it with `doc.get` through `hc connect`, for this computer and each connected machine from `hc ls`, and keeps terminals that are still live. It changes nothing.

A sandboxed agent (Codex by default) can't reach herdr-core: `hname` then reads this computer's saved layout (`~/.local/state/herdr-core/default/docs.json`) instead, without other machines, and `hc send` needs the agent's approval to run outside its sandbox. The saved layout doesn't say which program runs in a pane or which terminals are still open, so in that case shells count as agents for space and tab names, and terminals closed since the layout was saved are still listed.

Works with or without [herdr-spaces-tree](https://github.com/treemiddle/herdr-spaces-tree): naming a pane is Herdr's own.
