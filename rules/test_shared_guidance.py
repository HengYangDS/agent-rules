"""shared-guidance.py against a throwaway HOME: its modes, repetition rule and refusals."""

import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT = pathlib.Path(__file__).resolve().with_name("shared-guidance.py")


class Guidance(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.home = pathlib.Path(scratch.name).resolve() / "home"
        rules = self.home / "projects/agent-rules/rules"
        rules.mkdir(parents=True)
        self.reply = rules / "reply-form.md"
        self.reply.write_text("Reply in the owner's form.\n")
        self.body = rules / "AGENTS.md"
        self.body.write_text(f"Shared rules.\n@{self.reply}\n")

    def run_hook(self, *args, stdin="", home=None):
        return subprocess.run(
            [sys.executable, "-I", str(SCRIPT), *args],
            env={**os.environ, "HOME": str(home or self.home)},
            input=stdin,
            capture_output=True,
            text=True,
            timeout=60,
        )

    def test_default_prints_the_body_with_its_import_and_repeats_only_after_it_is_gone(self):
        done = self.run_hook()
        self.assertEqual(done.returncode, 0, done.stderr)
        context = json.loads(done.stdout)["context"]
        self.assertIn("Shared rules.", context)
        self.assertIn("Reply in the owner's form.", context)
        self.assertNotIn(f"@{self.reply}", context)

        seen = json.dumps({"extra": {"conversation_history": [{"content": context}]}})
        again = self.run_hook(stdin=seen)
        self.assertEqual((again.returncode, again.stdout), (0, ""))

    def test_plain_names_the_event_and_imports_only_lists_the_imported_files(self):
        done = self.run_hook("--plain")
        self.assertEqual(done.returncode, 0, done.stderr)
        output = json.loads(done.stdout)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "SessionStart")
        self.assertIn("Reply in the owner's form.", output["additionalContext"])

        subagent = json.loads(self.run_hook("--plain", "--hook-event", "SubagentStart").stdout)
        self.assertEqual(subagent["hookSpecificOutput"]["hookEventName"], "SubagentStart")

        payload = json.dumps({"hook_event_name": "SubagentStart"})
        named = json.loads(self.run_hook("--plain", stdin=payload).stdout)
        self.assertEqual(named["hookSpecificOutput"]["hookEventName"], "SubagentStart")

        only = self.run_hook("--imports-only")
        self.assertEqual(only.returncode, 0, only.stderr)
        self.assertIn("source: ~/projects/agent-rules/rules/reply-form.md", only.stdout)
        self.assertIn("Reply in the owner's form.", only.stdout)
        self.assertNotIn("Shared rules.", only.stdout)

    def test_missing_or_unsafe_guidance_fails_with_one_line_and_no_output(self):
        self.body.chmod(0o666)
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))
        self.assertEqual(
            refused.stderr.strip(), "Canonical workstation guidance could not be loaded."
        )

        self.body.chmod(0o644)
        self.body.unlink()
        self.assertEqual(self.run_hook("--plain").returncode, 1)

    def test_an_import_outside_home_is_refused(self):
        outside = pathlib.Path(tempfile.gettempdir()) / "elsewhere.md"
        self.body.write_text(f"Shared rules.\n@{outside}\n")
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))

    def test_traversal_and_symlinked_directory_escapes_are_refused(self):
        outside = self.home.parent / "outside.md"
        outside.write_text("SECRET OUTSIDE HOME\n")
        self.body.write_text(f"Shared rules.\n@{self.home}/../outside.md\n")
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))
        self.assertNotIn("SECRET OUTSIDE HOME", refused.stdout)

        link = self.home / "linked"
        link.symlink_to(outside.parent, target_is_directory=True)
        self.body.write_text(f"Shared rules.\n@{link}/outside.md\n")
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))
        self.assertNotIn("SECRET OUTSIDE HOME", refused.stdout)

    def test_a_home_relative_import_resolves_under_the_caller_home(self):
        self.body.write_text("Shared rules.\n@~/projects/agent-rules/rules/reply-form.md\n")
        done = self.run_hook()
        self.assertEqual(done.returncode, 0, done.stderr)
        context = json.loads(done.stdout)["context"]
        self.assertIn("Reply in the owner's form.", context)
        self.assertNotIn("@~/", context)

    def test_a_symlinked_home_and_a_link_inside_home_are_followed(self):
        alias = self.home.parent / "alias"
        alias.symlink_to(self.home, target_is_directory=True)
        only = self.run_hook("--imports-only", home=alias)
        self.assertEqual(only.returncode, 0, only.stderr)
        self.assertIn("source: ~/projects/agent-rules/rules/reply-form.md", only.stdout)

        (self.home / "link.md").symlink_to(self.reply)
        self.body.write_text("Shared rules.\n@~/link.md\n")
        self.assertIn("Reply in the owner's form.", self.run_hook().stdout)

    def test_a_symlink_loop_is_refused_with_one_line(self):
        loop = self.home / "loop.md"
        loop.symlink_to(loop)
        self.body.write_text("Shared rules.\n@~/loop.md\n")
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))
        self.assertEqual(len(refused.stderr.splitlines()), 1)

    def test_the_repository_rules_fit_the_delivery_limit(self):
        for name in ("AGENTS.md", "reply-form.md", "repository-layout.md"):
            target = self.home / "projects/agent-rules/rules" / name
            target.write_text(SCRIPT.with_name(name).read_text())
        done = self.run_hook("--plain")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("# How to write to the owner", done.stdout)
        self.assertIn("# Local Repository Families", done.stdout)

    def test_empty_and_oversized_guidance_are_refused(self):
        self.body.write_text("")
        self.assertEqual(self.run_hook().returncode, 1)

        self.body.write_text("x" * 98305)
        self.assertEqual(self.run_hook().returncode, 1)

        self.reply.write_text("r" * 60000)
        self.body.write_text("s" * 40000 + f"\n@{self.reply}\n")
        oversized = self.run_hook()
        self.assertEqual((oversized.returncode, oversized.stdout), (1, ""))

    def test_the_module_reads_its_imports_in_process(self):
        spec = importlib.util.spec_from_file_location("shared_guidance", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with mock.patch.dict(os.environ, {"HOME": str(self.home)}):
            self.assertEqual(module.import_target(f"@{self.reply}"), self.reply)
            self.assertIsNone(module.import_target("Shared rules."))
            expanded, imports = module.read_guidance()
        self.assertEqual(expanded, "Shared rules.\nReply in the owner's form.")
        self.assertEqual(imports, [(self.reply, "Reply in the owner's form.")])


if __name__ == "__main__":
    unittest.main()
