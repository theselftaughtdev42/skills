# skills
agent skills

Each skill lives in its own directory under `skills/`.

## Install

Install every skill in this repo globally for Claude Code:

```sh
npx skills add . -g -a claude-code --skill '*' -y --symlink
```

Install a single skill by name:

```sh
npx skills add . -g -a claude-code --skill <name> -y --symlink
```

This copies each skill into `~/.agents/skills` and symlinks it into `~/.claude/skills`. It is a copy, not a link back to this repo, so re-run after editing a skill. To refresh one that's already installed, remove it first (`npx skills remove <name> -g`).

## Shared files

Skills must be self-contained (installers drop symlinks), so files used by more than one skill live once under `shared/` and are copied into each skill under `skills/`. Edit the source under `shared/`, then run:

```sh
python3 scripts/sync_shared.py
```

`uv run pytest` fails if any copy has drifted from its source.
