"""Tests for the skills pack validator."""

import os
import sys

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "scripts"))

from validate_skills import parse_frontmatter, validate


def test_pack_is_valid():
    assert validate() == []


def test_parse_frontmatter():
    text = "---\nname: demo\ndescription: A demo skill for tests.\n---\n# Demo\n"
    fields = parse_frontmatter(text)
    assert fields["name"] == "demo"
    assert parse_frontmatter("# No frontmatter\n") is None


def test_validator_catches_bad_skill(tmp_path):
    skill = tmp_path / "broken"
    skill.mkdir()
    (skill / "SKILL.md").write_text(
        "---\nname: other\ndescription: short\n---\nbody\n")
    problems = validate(str(tmp_path))
    assert any("frontmatter name" in p for p in problems)
    assert any("description too short" in p for p in problems)
