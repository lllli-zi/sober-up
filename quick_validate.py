#!/usr/bin/env python3
"""Lightweight structural validation for the vibe-sober-up skill."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
FILES = {
    "skill": ROOT / "SKILL.md",
    "readme": ROOT / "README.md",
    "doctor": ROOT / "vibe_doctor.py",
    "doctor_tests": ROOT / "tests" / "test_vibe_doctor.py",
    "protocol": ROOT / "references" / "harness-protocol.md",
    "root_agents": ROOT / "references" / "root-agents-template.md",
    "templates": ROOT / "references" / "project-doc-templates.md",
    "scenarios": ROOT / "references" / "pressure-test-scenarios.md",
    "validation": ROOT / "references" / "validation-results.md",
    "issues": ROOT / "references" / "skill-issues.md",
    "design": ROOT / "docs" / "superpowers" / "specs" / "2026-07-30-v2-harness-design.md",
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

    skill_phrases = [
        "tree-shaped entry",
        "Fast",
        "Governed",
        "Spec",
        "Bootstrap/Audit",
        "Handoff/Compact",
        "vibe_doctor.py",
        "Two failed attempts",
        "@AGENTS.md",
    ]
    for phrase in skill_phrases:
        require(phrase in texts["skill"], f"missing skill phrase: {phrase}")

    protocol_phrases = [
        "one canonical owner",
        "REQ-<FEATURE>-NNN",
        "Unverified experiments",
        "semantic triggers",
        "Claude Code Harness",
    ]
    for phrase in protocol_phrases:
        require(phrase in texts["protocol"], f"missing protocol phrase: {phrase}")

    root_agent_phrases = [
        "树状入口、图状关联、单一权威节点",
        "Fast",
        "同一未变化假设连续失败两次",
        "python3 .vibe/vibe_doctor.py check .",
        "Stop",
    ]
    for phrase in root_agent_phrases:
        require(
            phrase in texts["root_agents"],
            f"missing generated AGENTS phrase: {phrase}",
        )

    require(
        "Legacy AGENTS.md Checklist (Migration Reference Only)" in texts["templates"],
        "legacy generated AGENTS block is not clearly deprecated",
    )
    require("Scenario 40" in texts["scenarios"], "latest pressure scenario missing")
    require("## VR-030 " in texts["validation"], "latest validation record missing")
    require("### SI-027 " in texts["issues"], "latest issue record missing")
    require("Agent Engineering Harness" in texts["readme"], "README omits harness role")
    require("claude-hook" in texts["doctor"], "doctor lacks Claude hook support")
    require("claude-track" in texts["doctor"], "doctor lacks Claude edit tracking")
    require("DOC_SYNC_REQUIRED" in texts["doctor"], "doctor lacks freshness gate")
    require("MEMORY_BLOAT" in texts["doctor"], "doctor lacks garbage-collection signal")
    require("MEMORY_GC_REQUIRED" in texts["doctor"], "doctor lacks blocking garbage collection")
    require("AGENTS_NOT_ROUTER" in texts["doctor"], "doctor lacks router-purity enforcement")
    require("test_install_preserves_claude" in texts["doctor_tests"], "doctor install test missing")
    require("graph-shaped cross-links" in texts["design"], "V2 design omits graph links")

    skill_lines = len(texts["skill"].splitlines())
    require(skill_lines <= 220, f"SKILL.md is too long: {skill_lines} lines")
    require("around every 10" not in texts["skill"], "turn-count hook remains in SKILL.md")
    require("对话约 10" not in texts["root_agents"], "turn-count hook remains in compact AGENTS")
    compile(texts["doctor"], str(FILES["doctor"]), "exec")
    compile(texts["doctor_tests"], str(FILES["doctor_tests"]), "exec")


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
