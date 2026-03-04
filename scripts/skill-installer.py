#!/usr/bin/env python3
"""Claude Skills Installer - Install AI agent skills from the Claude-Skills repository."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
TRACKING_FILE = Path.home() / ".claude" / "installed-skills.json"

AGENT_DIRS = {
    "claude": Path.home() / ".claude" / "skills",
    "cursor": Path.home() / ".cursor" / "skills",
    "vscode": Path.home() / ".vscode" / "claude-skills",
}


def load_tracking() -> dict:
    if TRACKING_FILE.exists():
        return json.loads(TRACKING_FILE.read_text())
    return {}


def save_tracking(data: dict) -> None:
    TRACKING_FILE.parent.mkdir(parents=True, exist_ok=True)
    TRACKING_FILE.write_text(json.dumps(data, indent=2))


def get_all_skills() -> dict[str, Path]:
    """Return a mapping of skill-name → skill directory."""
    skills = {}
    if not SKILLS_DIR.exists():
        return skills
    for path in sorted(SKILLS_DIR.rglob("*")):
        if path.is_dir() and any(path.iterdir()):
            # Only include leaf directories (actual skill dirs)
            has_subdirs_with_content = any(
                p.is_dir() and any(p.iterdir()) for p in path.iterdir()
            )
            if not has_subdirs_with_content:
                skills[path.name] = path
    return skills


def get_skills_in_group(group: str) -> dict[str, Path]:
    group_dir = SKILLS_DIR / group
    if not group_dir.exists():
        print(f"Error: group '{group}' not found.", file=sys.stderr)
        sys.exit(1)
    skills = {}
    for path in sorted(group_dir.iterdir()):
        if path.is_dir():
            skills[path.name] = path
    return skills


def cmd_list(args: argparse.Namespace) -> None:
    if args.group:
        skills = get_skills_in_group(args.group)
        print(f"Skills in group '{args.group}':")
    else:
        skills = get_all_skills()
        print("Available skills:")

    if not skills:
        print("  (none found)")
        return

    tracking = load_tracking()
    for name, path in skills.items():
        group = path.parent.name if path.parent != SKILLS_DIR else ""
        installed = "  [installed]" if name in tracking else ""
        group_label = f"  ({group})" if group else ""
        print(f"  {name}{group_label}{installed}")


def cmd_install(args: argparse.Namespace) -> None:
    all_skills = get_all_skills()
    skill_name = args.skill

    if skill_name not in all_skills:
        print(f"Error: skill '{skill_name}' not found.", file=sys.stderr)
        print(f"Run 'python {Path(__file__).name} list' to see available skills.")
        sys.exit(1)

    agent = args.agent
    if agent not in AGENT_DIRS:
        print(f"Error: unknown agent '{agent}'. Choose from: {', '.join(AGENT_DIRS)}", file=sys.stderr)
        sys.exit(1)

    skill_src = all_skills[skill_name]
    skill_dst = AGENT_DIRS[agent] / skill_name

    skill_dst.parent.mkdir(parents=True, exist_ok=True)
    if skill_dst.exists():
        shutil.rmtree(skill_dst)
    shutil.copytree(skill_src, skill_dst)
    print(f"Installed '{skill_name}' → {skill_dst}")

    if args.auto_update:
        tracking = load_tracking()
        tracking[skill_name] = {
            "agent": agent,
            "source": str(skill_src),
            "destination": str(skill_dst),
        }
        save_tracking(tracking)
        print(f"Tracking '{skill_name}' for auto-update.")


def cmd_update(args: argparse.Namespace) -> None:
    tracking = load_tracking()
    if not tracking:
        print("No skills tracked for updates.")
        return

    # Pull latest changes from the repo first
    try:
        subprocess.run(
            ["git", "pull", "--ff-only"],
            cwd=REPO_ROOT,
            check=True,
            capture_output=True,
        )
        print("Pulled latest changes from repository.")
    except subprocess.CalledProcessError:
        print("Warning: could not pull latest changes (continuing with local files).")

    for skill_name, info in tracking.items():
        src = Path(info["source"])
        dst = Path(info["destination"])
        if not src.exists():
            print(f"  Skipping '{skill_name}' — source no longer exists.")
            continue
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        print(f"  Updated '{skill_name}' → {dst}")

    print(f"Updated {len(tracking)} skill(s).")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Install and manage Claude AI agent skills.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python scripts/skill-installer.py list
  python scripts/skill-installer.py list --group engineering-team
  python scripts/skill-installer.py install senior-fullstack --agent claude --auto-update
  python scripts/skill-installer.py install content-creator --agent cursor --auto-update
  python scripts/skill-installer.py install ceo-advisor --agent vscode
  python scripts/skill-installer.py update
""",
    )
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")
    subparsers.required = True

    # list
    p_list = subparsers.add_parser("list", help="List available skills")
    p_list.add_argument("--group", metavar="GROUP", help="Filter by group")
    p_list.set_defaults(func=cmd_list)

    # install
    p_install = subparsers.add_parser("install", help="Install a skill")
    p_install.add_argument("skill", help="Skill name to install")
    p_install.add_argument(
        "--agent",
        required=True,
        choices=list(AGENT_DIRS),
        help="Target agent (claude, cursor, vscode)",
    )
    p_install.add_argument(
        "--auto-update",
        action="store_true",
        help="Track skill for future updates",
    )
    p_install.set_defaults(func=cmd_install)

    # update
    p_update = subparsers.add_parser("update", help="Update all tracked skills")
    p_update.set_defaults(func=cmd_update)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
