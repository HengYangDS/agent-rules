"""shared-guidance.py against a throwaway HOME: its modes, repetition rule and refusals."""

import contextlib
import importlib.util
import io
import json
import os
import pathlib
import re
import stat
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

SCRIPT = pathlib.Path(__file__).resolve().with_name("shared-guidance.py")
ROOT = SCRIPT.parent.parent
SPEC = ROOT / "openspec/specs/shared-guidance/spec.md"
# ~/.codex/hooks.json additionalContextLimit for the SessionStart and SubagentStart hooks.
CODEX_ADDITIONAL_CONTEXT_LIMIT = 16411


def load_module():
    spec = importlib.util.spec_from_file_location("shared_guidance", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
        self.module = load_module()

    def run_main(self, *args, payload=None, home=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.module.main(list(args), home=home or self.home, payload=payload or {})
        return code, out.getvalue(), err.getvalue()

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
        code, out, err = self.run_main()
        self.assertEqual(code, 0, err)
        context = json.loads(out)["context"]
        self.assertIn("Shared rules.", context)
        self.assertIn("Reply in the owner's form.", context)
        self.assertNotIn(f"@{self.reply}", context)

        again = self.run_main(payload={"extra": {"conversation_history": [{"content": context}]}})
        self.assertEqual(again, (0, "", ""))

        api_content = self.run_main(
            payload={"extra": {"conversation_history": [{"api_content": context}]}}
        )
        self.assertEqual(api_content, (0, "", ""))

    def test_plain_names_the_event_from_every_accepted_payload_key(self):
        for key in ("hook_event_name", "hookEventName", "event"):
            with self.subTest(key=key):
                code, out, err = self.run_main("--plain", payload={key: "SubagentStart"})
                self.assertEqual(code, 0, err)
                output = json.loads(out)["hookSpecificOutput"]
                self.assertEqual(output["hookEventName"], "SubagentStart")
                self.assertIn("Reply in the owner's form.", output["additionalContext"])

        code, out, err = self.run_main("--plain")
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["hookEventName"], "SessionStart")

    def test_missing_or_unsafe_guidance_fails_with_one_line_and_no_output(self):
        self.body.chmod(0o666)
        code, out, err = self.run_main()
        self.assertEqual((code, out), (1, ""))
        self.assertEqual(err.strip(), "Canonical workstation guidance could not be loaded.")

        self.body.chmod(0o644)
        self.body.unlink()
        self.assertEqual(self.run_main("--plain")[0], 1)

    def test_a_non_regular_file_and_a_foreign_owner_are_refused(self):
        pipe = types.SimpleNamespace(st_mode=stat.S_IFIFO | 0o600, st_uid=os.getuid())
        with mock.patch.object(self.module.os, "fstat", return_value=pipe):
            self.assertEqual(self.run_main()[0], 1)

        foreign = types.SimpleNamespace(st_mode=stat.S_IFREG | 0o600, st_uid=os.getuid() + 1)
        with mock.patch.object(self.module.os, "fstat", return_value=foreign):
            self.assertEqual(self.run_main()[0], 1)

    def test_an_import_outside_home_is_refused(self):
        outside = self.home.parent / "elsewhere.md"
        outside.write_text("SECRET OUTSIDE HOME\n")
        self.body.write_text(f"Shared rules.\n@{outside}\n")
        self.assertEqual(self.run_main()[:2], (1, ""))

    def test_traversal_and_symlinked_directory_escapes_are_refused(self):
        outside = self.home.parent / "outside.md"
        outside.write_text("SECRET OUTSIDE HOME\n")
        self.body.write_text(f"Shared rules.\n@{self.home}/../outside.md\n")
        code, out, _ = self.run_main()
        self.assertEqual((code, out), (1, ""))
        self.assertNotIn("SECRET OUTSIDE HOME", out)

        link = self.home / "linked"
        link.symlink_to(outside.parent, target_is_directory=True)
        self.body.write_text(f"Shared rules.\n@{link}/outside.md\n")
        code, out, _ = self.run_main()
        self.assertEqual((code, out), (1, ""))
        self.assertNotIn("SECRET OUTSIDE HOME", out)

    def test_a_home_relative_import_resolves_under_the_caller_home(self):
        self.body.write_text("Shared rules.\n@~/projects/agent-rules/rules/reply-form.md\n")
        code, out, err = self.run_main()
        self.assertEqual(code, 0, err)
        context = json.loads(out)["context"]
        self.assertIn("Reply in the owner's form.", context)
        self.assertNotIn("@~/", context)

    def test_a_symlinked_home_and_a_link_inside_home_are_followed(self):
        alias = self.home.parent / "alias"
        alias.symlink_to(self.home, target_is_directory=True)
        code, out, err = self.run_main(home=alias)
        self.assertEqual(code, 0, err)
        self.assertIn("source: ~/projects/agent-rules/rules/AGENTS.md", json.loads(out)["context"])

        (self.home / "link.md").symlink_to(self.reply)
        self.body.write_text("Shared rules.\n@~/link.md\n")
        self.assertEqual(self.run_main()[0], 0)

    def test_a_symlink_loop_is_refused_with_one_line(self):
        loop = self.home / "loop.md"
        loop.symlink_to(loop)
        self.body.write_text("Shared rules.\n@~/loop.md\n")
        code, out, err = self.run_main()
        self.assertEqual((code, out), (1, ""))
        self.assertEqual(len(err.splitlines()), 1)

    def test_the_repository_rules_fit_the_delivery_limit(self):
        for name in ("AGENTS.md", "reply-form.md", "repository-layout.md"):
            target = self.home / "projects/agent-rules/rules" / name
            target.write_text(SCRIPT.with_name(name).read_text())
        code, out, err = self.run_main("--plain")
        self.assertEqual(code, 0, err)
        self.assertIn("# How to write to the owner", out)
        self.assertIn("# Local Repository Families", out)

    def test_empty_and_oversized_guidance_are_refused(self):
        self.body.write_text("")
        self.assertEqual(self.run_main()[0], 1)

        self.body.write_text("x" * (self.module.MAX_BYTES + 1))
        self.assertEqual(self.run_main()[0], 1)

        self.reply.write_text("r" * 60000)
        self.body.write_text("s" * 40000 + f"\n@{self.reply}\n")
        self.assertEqual(self.run_main()[:2], (1, ""))

    def test_the_module_reads_its_imports_in_process(self):
        self.assertEqual(self.module.import_target(f"@{self.reply}", self.home), self.reply)
        self.assertIsNone(self.module.import_target("Shared rules.", self.home))
        self.assertEqual(
            self.module.read_guidance(self.home), "Shared rules.\nReply in the owner's form."
        )

    def test_the_spec_states_the_program_limit(self):
        stated = {
            int(value.replace(",", ""))
            for value in re.findall(r"larger than ([\d,]+) bytes", SPEC.read_text())
        }
        self.assertEqual(stated, {self.module.MAX_BYTES})
        for delta in (ROOT / "openspec/changes").glob("*/specs/shared-guidance/spec.md"):
            stated_delta = {
                int(value.replace(",", ""))
                for value in re.findall(r"larger than ([\d,]+) bytes", delta.read_text())
            }
            if stated_delta:
                self.assertEqual(stated_delta, {self.module.MAX_BYTES}, delta)

    def test_the_plain_body_fits_the_codex_token_limit(self):
        try:
            import tiktoken
        except ImportError:
            self.skipTest("tiktoken is not installed")
        for name in ("AGENTS.md", "reply-form.md", "repository-layout.md"):
            target = self.home / "projects/agent-rules/rules" / name
            target.write_text(SCRIPT.with_name(name).read_text())
        plain = self.run_hook("--plain")
        self.assertEqual(plain.returncode, 0, plain.stderr)
        body = json.loads(plain.stdout)["hookSpecificOutput"]["additionalContext"]
        tokens = len(tiktoken.get_encoding("o200k_base").encode(body))
        self.assertLessEqual(tokens, CODEX_ADDITIONAL_CONTEXT_LIMIT)

    def test_the_script_reads_the_hook_payload_from_stdin(self):
        context = json.loads(self.run_hook().stdout)["context"]
        seen = json.dumps({"extra": {"conversation_history": [{"content": context}]}})
        again = self.run_hook(stdin=seen)
        self.assertEqual((again.returncode, again.stdout), (0, ""))

        payload = json.dumps({"hook_event_name": "SubagentStart"})
        named = self.run_hook("--plain", stdin=payload)
        self.assertEqual(named.returncode, 0, named.stderr)
        self.assertEqual(
            json.loads(named.stdout)["hookSpecificOutput"]["hookEventName"], "SubagentStart"
        )

    def test_the_script_runs_as_a_program_with_a_host_home(self):
        plain = self.run_hook("--plain")
        self.assertEqual(plain.returncode, 0, plain.stderr)
        self.assertEqual(
            json.loads(plain.stdout)["hookSpecificOutput"]["hookEventName"], "SessionStart"
        )
        self.assertIn("Reply in the owner's form.", plain.stdout)

        self.body.chmod(0o666)
        refused = self.run_hook()
        self.assertEqual((refused.returncode, refused.stdout), (1, ""))
        self.assertEqual(
            refused.stderr.strip(), "Canonical workstation guidance could not be loaded."
        )


if __name__ == "__main__":
    unittest.main()
