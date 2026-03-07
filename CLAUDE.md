# Claude Skills Repository

This repository contains the Claude Skills Library and the skill installer.

## Quick Start

```bash
# List all available skills
python scripts/skill-installer.py list

# List skills in a specific group
python scripts/skill-installer.py list --group engineering-team

# Install a skill
python scripts/skill-installer.py install senior-fullstack --agent claude --auto-update
python scripts/skill-installer.py install content-creator --agent cursor --auto-update
python scripts/skill-installer.py install ceo-advisor --agent vscode

# Keep skills up to date
python scripts/skill-installer.py update
```

## Supported Agents

| Agent     | Target Directory              |
|-----------|-------------------------------|
| `claude`  | `~/.claude/skills/`           |
| `cursor`  | `.cursor/skills/`             |
| `vscode`  | `.github/skills/`             |
| `copilot` | `.github/skills/`             |
| `codex`   | `~/.codex/skills/`            |
| `goose`   | `~/.config/goose/skills/`     |
| `project` | `.skills/` *(default)*        |
