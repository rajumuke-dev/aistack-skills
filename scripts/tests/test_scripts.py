"""Run with: python3 -m unittest discover scripts/tests"""
import json, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sync, validate

ENTRY = {"slug": "demo", "title": "Demo", "category": "data", "source": "community", "install": "x", "status": "copied",
         "upstream": "a/b", "commit": "a" * 40, "kind": "single", "dir": "skills/demo"}

class ValidateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name); self.skill = self.root / "skills" / "demo"
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: demo\ndescription: A demo\n---\nHi\n")
        (self.skill / "LICENSE").write_text("MIT")
        (self.skill / "AISTACK_SOURCE.md").write_text("# Source")

    def run_on(self, *entries, only=()):
        (self.root / "manifest.json").write_text(json.dumps(entries))
        return validate.validate(self.root, only)

    def test_valid_skill(self):
        self.assertEqual(self.run_on(ENTRY), [])

    def test_missing_licence(self):
        (self.skill / "LICENSE").unlink()
        self.assertEqual(self.run_on(ENTRY), ["demo: no LICENSE file in the skill folder"])

    def test_missing_description(self):
        (self.skill / "SKILL.md").write_text("---\nname: demo\n---\n")
        self.assertEqual(self.run_on(ENTRY), ["demo: SKILL.md frontmatter has no 'description'"])

    def test_duplicate_and_unlisted(self):
        (self.root / "skills" / "stray").mkdir()
        found = self.run_on(ENTRY, ENTRY)
        self.assertIn("demo: listed more than once in manifest.json", found)
        self.assertIn("stray: folder exists but manifest.json does not list it as copied", found)

    def test_only_checks_named_skills(self):
        broken = {**ENTRY, "slug": "gone", "dir": "skills/gone"}
        self.assertEqual(self.run_on(ENTRY, broken, only=("demo",)), [])
        self.assertEqual(self.run_on(ENTRY, only=("nope",)), ["nope: not in manifest.json"])

    def test_linked_needs_reason(self):
        linked = {**ENTRY, "slug": "app", "status": "linked", "url": "https://example.com"}
        self.assertEqual(self.run_on(ENTRY, linked), ["app: linked skill has no 'reason'"])

    def test_valid_pack(self):
        (self.skill / "SKILL.md").unlink()
        (self.skill / "inner").mkdir()
        (self.skill / "inner" / "SKILL.md").write_text("---\nname: inner\ndescription: x\n---\n")
        self.assertEqual(self.run_on({**ENTRY, "kind": "pack"}), [])

    def test_missing_skill_md(self):
        (self.skill / "SKILL.md").unlink()
        self.assertEqual(self.run_on(ENTRY),
                         ['demo: no SKILL.md (a folder of several skills needs "kind": "pack")'])

    def test_pack_without_skill_md(self):
        (self.skill / "SKILL.md").unlink()
        self.assertEqual(self.run_on({**ENTRY, "kind": "pack"}), ["demo: pack contains no SKILL.md"])

    def test_short_commit(self):
        self.assertEqual(self.run_on({**ENTRY, "commit": "abc1234"}),
                         ["demo: 'commit' must be the full 40-character upstream commit"])

    def test_unknown_status(self):
        self.assertEqual(self.run_on({**ENTRY, "status": "bogus"}, only=("demo",)),
                         ["demo: unknown status 'bogus' (use 'copied' or 'linked')"])

    def test_wrong_dir(self):
        self.assertEqual(self.run_on({**ENTRY, "dir": "skills/other"}), ["demo: dir must be 'skills/demo'"])

    def test_invalid_slug(self):
        self.assertEqual(self.run_on({**ENTRY, "slug": "Bad_Slug"}, only=("Bad_Slug",)),
                         ["Bad_Slug: slug must be lowercase words joined by single hyphens"])

    def test_manifest_not_json(self):
        (self.root / "manifest.json").write_text("{not json")
        found = validate.validate(self.root)
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith("manifest.json: not valid JSON"))

    def test_no_frontmatter(self):
        (self.skill / "SKILL.md").write_text("Just text, no frontmatter\n")
        self.assertEqual(self.run_on(ENTRY), ["demo: SKILL.md has no frontmatter"])

class CopyTreeTest(unittest.TestCase):
    def test_links_leaving_the_clone_are_skipped(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t); repo = t / "repo"; skill = repo / "skill"
            skill.mkdir(parents=True); (repo / ".git").mkdir(); (t / "outside").mkdir()
            (t / "outside" / "secret").write_text("s"); (repo / ".git" / "config").write_text("s")
            (repo / "shared.md").write_text("ok"); (skill / "SKILL.md").write_text("ok")
            (skill / "shared.md").symlink_to("../shared.md")
            (skill / "file").symlink_to(t / "outside" / "secret")
            (skill / "folder").symlink_to(t / "outside")
            (skill / "gitconfig").symlink_to("../.git/config")
            (skill / "loop").symlink_to("..")
            (skill / "broken").symlink_to("nowhere")
            sync.copy_tree(skill, t / "out", repo)
            self.assertEqual(sorted(p.name for p in (t / "out").iterdir()), ["SKILL.md", "shared.md"])
            self.assertFalse((t / "out" / "shared.md").is_symlink())

if __name__ == "__main__":
    unittest.main()
