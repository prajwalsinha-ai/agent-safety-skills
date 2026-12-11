"""Validate every skill in the pack.

A skill is a folder under skills/ with a SKILL.md whose YAML frontmatter
carries a name matching the folder and a description an agent can match
against a task. Broken frontmatter means the skill silently never loads,
so CI checks it.
"""

import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def validate(skills_dir=SKILLS_DIR):
    problems = []
    names = sorted(os.listdir(skills_dir))
    if not names:
        problems.append("no skills found in %s" % skills_dir)
    for name in names:
        path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(path):
            problems.append("%s: missing SKILL.md" % name)
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        fields = parse_frontmatter(text)
        if fields is None:
            problems.append("%s: missing YAML frontmatter" % name)
            continue
        if fields.get("name") != name:
            problems.append("%s: frontmatter name is %r"
                            % (name, fields.get("name")))
        if len(fields.get("description", "")) < 40:
            problems.append("%s: description too short to match tasks"
                            % name)
        if len(text) < 400:
            problems.append("%s: body too short to be useful" % name)
    return problems


def main():
    problems = validate()
    if problems:
        for problem in problems:
            print("FAIL:", problem)
        return 1
    count = len(os.listdir(SKILLS_DIR))
    print("OK: %d skills valid" % count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
