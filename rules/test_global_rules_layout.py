"""Every workstation global rule document lives in this repository's rules directory."""

import re
import shutil
import subprocess
import unittest
from pathlib import Path

RULES = Path(__file__).resolve().parent
ROOT = RULES.parent
DOCUMENTS = (
    "AGENTS.md",
    "reply-form.md",
    "convention.md",
    "claude-harness.md",
    "repository-layout.md",
)


class GlobalRulesLayout(unittest.TestCase):
    def test_every_global_rule_document_lives_in_rules(self):
        found = tuple(sorted(str(path.relative_to(RULES)) for path in RULES.rglob("*.md")))
        self.assertEqual(found, tuple(sorted(DOCUMENTS)))
        for name in DOCUMENTS:
            with self.subTest(name=name):
                path = RULES / name
                self.assertTrue(path.is_file())
                self.assertTrue(path.read_text().strip())

    def test_shared_rules_import_the_repository_reply_form(self):
        imports = [
            line[1:]
            for line in (RULES / "AGENTS.md").read_text().splitlines()
            if line.startswith("@")
        ]
        self.assertEqual(
            imports,
            [
                "~/projects/agent-rules/rules/reply-form.md",
                "~/projects/agent-rules/rules/repository-layout.md",
            ],
        )

    def test_the_record_convention_matches_its_generator(self):
        if shutil.which("symphron") is None:
            self.skipTest("symphron is not installed")
        output = subprocess.run(
            ["symphron", "convention"], capture_output=True, text=True, timeout=30, check=True
        ).stdout
        self.assertEqual((RULES / "convention.md").read_text(), output)

    def test_the_version_sources_agree(self):
        manifest = (ROOT / "pyproject.toml").read_text()
        declared = re.search(r'^version = "([^"]+)"', manifest, re.MULTILINE).group(1)
        self.assertEqual((ROOT / "VERSION").read_text().strip(), declared)
