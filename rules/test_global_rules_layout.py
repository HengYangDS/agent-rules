"""Every workstation global rule document lives in this repository's rules directory."""

import unittest
from pathlib import Path

RULES = Path(__file__).resolve().parent
DOCUMENTS = (
    "AGENTS.md",
    "reply-form.md",
    "convention.md",
    "claude-harness.md",
    "repository-layout.md",
)


class GlobalRulesLayout(unittest.TestCase):
    def test_every_global_rule_document_lives_in_rules(self):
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
