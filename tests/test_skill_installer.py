"""Tests for the skill-installer script."""

import json
import importlib.util
import sys
from pathlib import Path

import pytest

# Load skill-installer.py by path (filename contains hyphens, can't import normally)
_spec = importlib.util.spec_from_file_location(
    "skill_installer",
    Path(__file__).parent.parent / "scripts" / "skill-installer.py",
)
si = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(si)


@pytest.fixture(autouse=True)
def patch_skills_dir(tmp_path, monkeypatch):
    """Point SKILLS_DIR at a temporary directory for all tests."""
    monkeypatch.setattr(si, "SKILLS_DIR", tmp_path / "skills")
    monkeypatch.setattr(si, "TRACKING_FILE", tmp_path / "installed-skills.json")
    return tmp_path


def make_skill(tmp_path, group: str, name: str) -> Path:
    skill_dir = si.SKILLS_DIR / group / name
    skill_dir.mkdir(parents=True)
    (skill_dir / "skill.md").write_text(f"# {name}")
    return skill_dir


class TestGetAllSkills:
    def test_empty_skills_dir(self):
        si.SKILLS_DIR.mkdir(parents=True)
        assert si.get_all_skills() == {}

    def test_returns_leaf_skill_dirs(self, tmp_path):
        make_skill(tmp_path, "engineering-team", "senior-fullstack")
        make_skill(tmp_path, "content-team", "content-creator")
        skills = si.get_all_skills()
        assert "senior-fullstack" in skills
        assert "content-creator" in skills
        assert len(skills) == 2

    def test_no_skills_dir(self):
        # SKILLS_DIR does not exist
        assert si.get_all_skills() == {}


class TestGetSkillsInGroup:
    def test_returns_skills_in_group(self, tmp_path):
        make_skill(tmp_path, "engineering-team", "senior-fullstack")
        make_skill(tmp_path, "engineering-team", "ceo-advisor")
        make_skill(tmp_path, "content-team", "content-creator")
        skills = si.get_skills_in_group("engineering-team")
        assert set(skills) == {"senior-fullstack", "ceo-advisor"}

    def test_missing_group_exits(self, tmp_path):
        si.SKILLS_DIR.mkdir(parents=True)
        with pytest.raises(SystemExit):
            si.get_skills_in_group("nonexistent-group")


class TestTracking:
    def test_load_empty_tracking(self):
        assert si.load_tracking() == {}

    def test_save_and_load_tracking(self):
        data = {"my-skill": {"agent": "claude", "source": "/a", "destination": "/b"}}
        si.save_tracking(data)
        assert si.load_tracking() == data
