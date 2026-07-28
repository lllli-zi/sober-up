#!/usr/bin/env python3
"""Lightweight structural validation for the vibe-sober-up skill."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
FILES = {
    "skill": ROOT / "SKILL.md",
    "templates": ROOT / "references" / "project-doc-templates.md",
    "scenarios": ROOT / "references" / "pressure-test-scenarios.md",
    "validation": ROOT / "references" / "validation-results.md",
    "issues": ROOT / "references" / "skill-issues.md",
}

ROOT_DOCS = [
    "AGENTS.md",
    "CLAUDE.md",
    "PRD.md",
    "ARCHITECTURE.md",
    "DATABASE.md",
    "DESIGN.md",
    "TASKS.md",
    "PROGRESS.md",
    "LEARNINGS.md",
    "DECISIONS.md",
    "CHANGELOG.md",
]


def fail(message: str) -> None:
    print(f"quick_validate.py: fail: {message}", file=sys.stderr)
    raise SystemExit(1)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def read_files() -> dict[str, str]:
    texts = {}
    for name, path in FILES.items():
        require(path.exists(), f"missing {path}")
        texts[name] = path.read_text(encoding="utf-8")
    return texts


def validate_frontmatter(skill: str) -> None:
    require(skill.startswith("---\n"), "SKILL.md missing YAML frontmatter")
    end = skill.find("\n---\n", 4)
    require(end != -1, "SKILL.md frontmatter is not closed")
    frontmatter = skill[4:end]
    require("\nname: vibe-sober-up\n" in f"\n{frontmatter}\n", "skill name missing")
    require("description:" in frontmatter, "skill description missing")
    require(len(frontmatter) <= 1024, "frontmatter exceeds 1024 characters")


def validate_template_fences(templates: str) -> None:
    open_fence = False
    for line_no, line in enumerate(templates.splitlines(), 1):
        if line.startswith("~~~"):
            open_fence = not open_fence
    require(not open_fence, "project-doc-templates.md has unbalanced ~~~ fences")


def validate_required_content(texts: dict[str, str]) -> None:
    for doc in ROOT_DOCS:
        require(doc in texts["templates"], f"{doc} missing from templates")
        require(doc in texts["skill"], f"{doc} missing from SKILL.md")

    required_phrases = [
        "default software-project set",
        "Check for missing standard root docs",
        "database facts",
        "Doc Sync Report",
        "Confirm-Then-Write",
        "Write-Dedupe",
        "Write-Learning",
        "待确认",
        "未使用数据库",
    ]
    for phrase in required_phrases:
        require(phrase in texts["skill"], f"missing skill phrase: {phrase}")

    require("Scenario 29" in texts["scenarios"], "latest pressure scenario missing")
    require("VR-028" in texts["validation"], "latest validation record missing")
    require("SI-022" in texts["issues"], "latest issue record missing")

    old_no_update = (
        "product meaning, architecture contracts, reusable UI rules, task state"
    )
    require(old_no_update not in texts["skill"], "old no-update sentence omits database")
    require(old_no_update not in texts["templates"], "generated AGENTS no-update sentence omits database")


def validate_scenario_sequence(scenarios: str) -> None:
    found = [int(n) for n in re.findall(r"## Scenario (\d+):", scenarios)]
    require(found, "no pressure scenarios found")
    expected = list(range(1, max(found) + 1))
    require(found == expected, f"scenario sequence mismatch: found {found}")


def main() -> None:
    texts = read_files()
    validate_frontmatter(texts["skill"])
    validate_template_fences(texts["templates"])
    validate_required_content(texts)
    validate_scenario_sequence(texts["scenarios"])
    print("quick_validate.py: pass")


if __name__ == "__main__":
    main()
