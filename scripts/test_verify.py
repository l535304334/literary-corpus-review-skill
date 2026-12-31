"""Regression tests using only the project's licensed fictional demonstration."""
import csv
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import verify


class VerifyContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / verify.NAME
        self.root.mkdir()
        for name in ("SKILL.md", "LICENSE"):
            shutil.copy2(verify.ROOT / name, self.root / name)
        for folder in ("agents", "assets", "references"):
            shutil.copytree(verify.ROOT / folder, self.root / folder)
        (self.root / "examples/demo").mkdir(parents=True)
        shutil.copytree(verify.ROOT / "examples/corpus", self.root / "examples/corpus")
        shutil.copy2(verify.ROOT / "examples/demo/evidence.csv", self.root / "examples/demo/evidence.csv")

    def mutate_evidence(self, **changes):
        evidence = self.root / "examples/demo/evidence.csv"
        with evidence.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        rows[0].update(changes)
        with evidence.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    def test_known_fictional_quotes_and_core_members(self):
        with patch.object(verify, "ROOT", self.root):
            verify.check_sample_quotes()
            self.assertEqual(len(verify.distribution()), 11)

    def test_evidence_must_name_the_actual_corpus_file(self):
        self.mutate_evidence(file="unrelated/W01-v1.txt")
        with patch.object(verify, "ROOT", self.root):
            with self.assertRaises(ValueError):
                verify.check_sample_quotes()

    def test_evidence_id_must_not_be_blank(self):
        self.mutate_evidence(id=" ")
        with patch.object(verify, "ROOT", self.root):
            with self.assertRaises(ValueError):
                verify.check_sample_quotes()

    def test_extra_binary_must_not_enter_distribution(self):
        (self.root / "assets/templates/private-placeholder.bin").write_bytes(b"SYNTHETIC MARKER")
        with patch.object(verify, "ROOT", self.root):
            with self.assertRaises(ValueError):
                verify.distribution()

    def test_unreviewed_markdown_must_not_enter_distribution(self):
        (self.root / "references/.draft.md").write_text("SYNTHETIC DRAFT", encoding="utf-8")
        with patch.object(verify, "ROOT", self.root):
            with self.assertRaises(ValueError):
                verify.distribution()


if __name__ == "__main__":
    unittest.main()
