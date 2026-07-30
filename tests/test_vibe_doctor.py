import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "vibe_doctor.py"


def load_doctor():
    spec = importlib.util.spec_from_file_location("vibe_doctor", MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load vibe_doctor.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class VibeDoctorTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project = Path(self.temp_dir.name)
        (self.project / "AGENTS.md").write_text(
            "# Project Rules\n\nRead task-relevant project memory.\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def codes(self, findings):
        return {finding.code for finding in findings}

    def test_fast_check_does_not_fail_for_missing_full_memory_set(self):
        doctor = load_doctor()
        findings = doctor.check_project(self.project, strict=False)

        errors = [item for item in findings if item.severity == "error"]
        self.assertEqual(errors, [])
        self.assertIn("MEMORY_DOC_MISSING", self.codes(findings))

    def test_strict_check_requires_standard_memory_docs(self):
        doctor = load_doctor()
        findings = doctor.check_project(self.project, strict=True)

        errors = [item for item in findings if item.severity == "error"]
        self.assertTrue(errors)
        self.assertIn("MEMORY_DOC_MISSING", self.codes(errors))

    def test_claude_bridge_must_be_first_non_empty_line(self):
        doctor = load_doctor()
        (self.project / "CLAUDE.md").write_text(
            "# Claude notes\n\n@AGENTS.md\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("CLAUDE_BRIDGE_INVALID", self.codes(findings))

    def test_install_preserves_claude_content_and_existing_hooks(self):
        doctor = load_doctor()
        (self.project / "CLAUDE.md").write_text(
            "# Existing Claude notes\n\nKeep this content.\n",
            encoding="utf-8",
        )
        settings_path = self.project / ".claude" / "settings.json"
        settings_path.parent.mkdir()
        settings_path.write_text(
            json.dumps(
                {
                    "permissions": {"allow": ["Bash(npm test)"]},
                    "hooks": {
                        "Notification": [
                            {
                                "matcher": "",
                                "hooks": [
                                    {"type": "command", "command": "echo existing"}
                                ],
                            }
                        ]
                    },
                }
            ),
            encoding="utf-8",
        )

        doctor.install_harness(self.project, claude_hook=True)
        doctor.install_harness(self.project, claude_hook=True)

        claude_text = (self.project / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertTrue(claude_text.startswith("@AGENTS.md\n"))
        self.assertEqual(claude_text.count("@AGENTS.md"), 1)
        self.assertIn("Keep this content.", claude_text)

        settings = json.loads(settings_path.read_text(encoding="utf-8"))
        self.assertEqual(settings["permissions"]["allow"], ["Bash(npm test)"])
        self.assertIn("Notification", settings["hooks"])
        stop_hooks = settings["hooks"]["Stop"]
        commands = [
            hook["command"]
            for group in stop_hooks
            for hook in group.get("hooks", [])
            if hook.get("type") == "command"
        ]
        expected = (
            'python3 "$CLAUDE_PROJECT_DIR/.vibe/vibe_doctor.py" claude-hook'
        )
        self.assertEqual(commands.count(expected), 1)
        track_hooks = settings["hooks"]["PostToolUse"]
        track_commands = [
            hook["command"]
            for group in track_hooks
            for hook in group.get("hooks", [])
            if hook.get("type") == "command"
        ]
        expected_track = (
            'python3 "$CLAUDE_PROJECT_DIR/.vibe/vibe_doctor.py" claude-track'
        )
        self.assertEqual(track_commands.count(expected_track), 1)
        self.assertTrue((self.project / ".vibe" / "vibe_doctor.py").exists())

    def test_completed_task_requires_verification_reference(self):
        doctor = load_doctor()
        (self.project / "TASKS.md").write_text(
            "# Tasks\n\n- [x] TASK-AUTH-001 Replace session backend\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("DONE_WITHOUT_EVIDENCE", self.codes(findings))

    def test_duplicate_ids_and_broken_links_are_errors(self):
        doctor = load_doctor()
        (self.project / "TASKS.md").write_text(
            "# Tasks\n\n- [ ] TASK-AUTH-001 First\n"
            "- [ ] TASK-AUTH-001 Duplicate\n"
            "- [ ] [Plan](specs/auth/missing.md)\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)
        codes = self.codes(findings)

        self.assertIn("DUPLICATE_ID", codes)
        self.assertIn("BROKEN_LINK", codes)

    def test_cross_file_id_reference_is_not_a_duplicate_definition(self):
        doctor = load_doctor()
        (self.project / "TASKS.md").write_text(
            "# Tasks\n\n- [ ] TASK-AUTH-001 Implement login\n",
            encoding="utf-8",
        )
        (self.project / "PROGRESS.md").write_text(
            "# Progress\n\nCurrent task: TASK-AUTH-001\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertNotIn("DUPLICATE_ID", self.codes(findings))

    def test_orphan_feature_directory_is_reported(self):
        doctor = load_doctor()
        feature = self.project / "specs" / "001-auth"
        feature.mkdir(parents=True)
        (feature / "spec.md").write_text("# Auth Spec\n", encoding="utf-8")

        findings = doctor.check_project(self.project)

        self.assertIn("ORPHAN_FEATURE_SPEC", self.codes(findings))

    def test_secret_pattern_is_error(self):
        doctor = load_doctor()
        (self.project / "DATABASE.md").write_text(
            "# Database\n\npassword = \"super-secret-value\"\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("POSSIBLE_SECRET", self.codes(findings))

    def test_changed_ui_file_requires_doc_sync_or_current_ack(self):
        doctor = load_doctor()
        changed = ["src/components/LoginCard.tsx"]

        findings = doctor.check_project(
            self.project,
            changed_files=changed,
        )

        self.assertIn("DOC_SYNC_REQUIRED", self.codes(findings))

        doctor.acknowledge_sync(
            self.project,
            domains=["design"],
            reason="Spelling-only UI text correction; no reusable design rule changed.",
            changed_files=changed,
        )
        findings = doctor.check_project(self.project, changed_files=changed)
        self.assertNotIn("DOC_SYNC_REQUIRED", self.codes(findings))

    def test_sync_ack_is_invalidated_when_changed_content_changes(self):
        doctor = load_doctor()
        target = self.project / "src" / "components" / "LoginCard.tsx"
        target.parent.mkdir(parents=True)
        target.write_text("first\n", encoding="utf-8")
        changed = ["src/components/LoginCard.tsx"]
        doctor.acknowledge_sync(
            self.project,
            domains=["design"],
            reason="No reusable design rule changed.",
            changed_files=changed,
        )
        target.write_text("second\n", encoding="utf-8")

        findings = doctor.check_project(self.project, changed_files=changed)

        self.assertIn("DOC_SYNC_REQUIRED", self.codes(findings))

    def test_changed_responsible_doc_satisfies_sync_gate(self):
        doctor = load_doctor()
        (self.project / "DESIGN.md").write_text(
            "# Design\n\nUpdated reusable component rule.\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(
            self.project,
            changed_files=["src/components/LoginCard.tsx", "DESIGN.md"],
        )

        self.assertNotIn("DOC_SYNC_REQUIRED", self.codes(findings))

    def test_claude_track_records_edited_file(self):
        result = subprocess.run(
            [sys.executable, str(MODULE_PATH), "claude-track"],
            input=json.dumps(
                {
                    "cwd": str(self.project),
                    "tool_name": "Edit",
                    "tool_input": {
                        "file_path": str(
                            self.project / "src" / "components" / "LoginCard.tsx"
                        )
                    },
                }
            ),
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        tracked = json.loads(
            (self.project / ".vibe" / "changed-files.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(tracked["files"], ["src/components/LoginCard.tsx"])

    def test_missing_validity_metadata_warns_and_strict_mode_errors(self):
        doctor = load_doctor()
        (self.project / "PRD.md").write_text("# PRD\n", encoding="utf-8")

        normal = doctor.check_project(self.project, strict=False)
        strict = doctor.check_project(self.project, strict=True)

        normal_finding = [
            item for item in normal if item.code == "VALIDITY_METADATA_MISSING"
        ]
        strict_finding = [
            item for item in strict if item.code == "VALIDITY_METADATA_MISSING"
        ]
        self.assertEqual(normal_finding[0].severity, "warning")
        self.assertEqual(strict_finding[0].severity, "error")

    def test_large_progress_file_emits_compaction_warning(self):
        doctor = load_doctor()
        lines = ["# Progress"] + [f"- historical detail {index}" for index in range(170)]
        (self.project / "PROGRESS.md").write_text(
            "\n".join(lines) + "\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("MEMORY_BLOAT", self.codes(findings))

    def test_severely_bloated_progress_blocks_until_garbage_collection(self):
        doctor = load_doctor()
        lines = ["# Progress"] + [f"- historical detail {index}" for index in range(260)]
        (self.project / "PROGRESS.md").write_text(
            "\n".join(lines) + "\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("MEMORY_GC_REQUIRED", self.codes(findings))

    def test_agents_domain_heading_is_rejected(self):
        doctor = load_doctor()
        (self.project / "AGENTS.md").write_text(
            "# Project Router\n\n## Architecture\n\nUse PostgreSQL.\n",
            encoding="utf-8",
        )

        findings = doctor.check_project(self.project)

        self.assertIn("AGENTS_NOT_ROUTER", self.codes(findings))

    def test_claude_stop_hook_blocks_on_deterministic_error(self):
        (self.project / "CLAUDE.md").write_text(
            "# Missing bridge\n",
            encoding="utf-8",
        )
        result = subprocess.run(
            [sys.executable, str(MODULE_PATH), "claude-hook"],
            input=json.dumps({"cwd": str(self.project)}),
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["decision"], "block")
        self.assertIn("CLAUDE_BRIDGE_INVALID", payload["reason"])


if __name__ == "__main__":
    unittest.main()
