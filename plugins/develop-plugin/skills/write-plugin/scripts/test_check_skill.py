"""Tests for check_skill.py, each on a small plugin that is right but for one fault.

python3 test_check_skill.py
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import check_skill

SKILL = """---
name: write-letters
description: How to write a letter.
---

# Write letters

Read `references/tone.md` first, and see `write-letters`, Pick the readers.

## Write the subject

Say what to do (Pick the readers, step 2), then ask `post:proof-reader`.

```markdown
## Not a heading
```

## Pick the readers
"""

MAP = """# Map of write-letters

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Write letters | Writes | — | untested |
| Write the subject | Says | Who gets it: Pick the readers. The tone: `references/tone.md` | `vague-subject` |
| Pick the readers | Picks | The post: `send-post`, Buy a stamp | untested |
| `references/tone.md` | Sets the tone | — | untested |
"""

# The same map with more columns, under other headings and in another order, and rows for the
# description and for one section of a reference.
WIDE_MAP = """# Map of write-letters

| Section | Adds | Tests | Holds | Does not hold, and where that goes | Limit |
|---|---|---|---|---|---|
| Description | Loads | untested | Triggers | The tone: `references/tone.md`, Set the tone and step 2 | 90 |
| Write letters | Writes | untested | Placement | Its tone: Set the tone | 90 |
| Write the subject | Says | `vague-subject` | Its form: short | Who gets it: Pick the readers | 90 |
| Pick the readers | Picks | untested | Who | The post: `send-post`, Buy a stamp | 90 |
| `references/tone.md`: Set the tone | Sets the tone | untested | Tone | — | 90 |
"""

FILES = {
    ".claude-plugin/plugin.json": '{"name": "post"}',
    "agents/proof-reader.md": "---\nname: proof-reader\n---\nRead it.\n",
    "evals/vague-subject/prompt.md": "never read",
    "skills/write-letters/SKILL.md": SKILL,
    "skills/write-letters/MAP.md": MAP,
    "skills/write-letters/references/tone.md": "# Set the tone\n\n`SKILL.md`, Write the subject, says when.\n",
}
SKILL_FILE, MAP_FILE = "skills/write-letters/SKILL.md", "skills/write-letters/MAP.md"
TONE = "skills/write-letters/references/tone.md"


def run(files, call):
    """The exit code and output of a call on the folder of a plugin made of these files."""
    with tempfile.TemporaryDirectory() as folder:
        for name, text in files.items():
            path = Path(folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8")
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            code = call(folder)
        return code, printed.getvalue()


def check(changes=(), *, files=FILES, needs_map=()):
    """The exit code and output for a plugin, the right one by default, with (file, old, new) changes made."""
    files = dict(files)
    for name, old, new in changes:
        assert old in files.get(name, ""), old
        files[name] = files[name].replace(old, new)
    return run(files, lambda folder: check_skill.main([folder], needs_map=[Path(folder, name) for name in needs_map]))


class CheckSkill(unittest.TestCase):
    def test_a_right_plugin_passes(self):
        code, printed = check()
        self.assertEqual((code, printed.count("FAULT"), printed.count("look  ")), (0, 0, 0), printed)

    def test_each_fault_is_found(self):
        cases = {
            "no row for the section": [(SKILL_FILE, "## Pick the readers", "## Pick the readers\n\n## Post it")],
            "matches no heading": [(MAP_FILE, "| Pick the readers |", "| Pick a reader |")],
            "not in the order": [
                (MAP_FILE, "| Write letters | Writes | — | untested |\n", ""),
                (MAP_FILE, "| `references", "| Write letters | Writes | — | untested |\n| `references"),
            ],
            "no row for the file": [(MAP_FILE, "| `references/tone.md` | Sets the tone | — | untested |\n", "")],
            "matches no file": [(MAP_FILE, "| `references/tone.md` |", "| `references/style.md` |")],
            "points to nothing: 'Pick someone'": [(MAP_FILE, ": Pick the readers.", ": Pick someone.")],
            "names a test that is not there": [(MAP_FILE, "vague-subject", "clear-subject")],
            "no such file": [(SKILL_FILE, "Read `references/tone.md`", "Read `references/tones.md`")],
            "SKILL.md has no section": [(TONE, "Write the subject", "Write the title")],
            "write-letters has no section": [(SKILL_FILE, "`write-letters`, Pick", "`write-letters`, Choose")],
            "no such skill or agent": [(SKILL_FILE, "post:proof-reader", "post:checker")],
            "no description": [(SKILL_FILE, "description: How to write a letter.\n", "")],
        }
        for fault, changes in cases.items():
            with self.subTest(fault):
                code, printed = check(changes)
                self.assertEqual(code, 1, printed)
                self.assertIn(fault, printed)

    def test_a_missing_map_is_a_fault_only_where_one_is_needed(self):
        # One skill was edited, the other nobody touched, and neither has a map.
        other = {"skills/pack-boxes/SKILL.md": "---\nname: pack-boxes\ndescription: Packs.\n---\n\n# Pack boxes\n"}
        files = {name: text for name, text in FILES.items() if name != MAP_FILE} | other
        for needs_map, code, faults, looks in (
            ((), 0, [], ["pack-boxes", "write-letters"]),
            (("skills/write-letters",), 1, ["write-letters"], ["pack-boxes"]),
            ((".",), 1, ["pack-boxes", "write-letters"], []),
        ):
            with self.subTest(needs_map):
                found, printed = check(files=files, needs_map=needs_map)
                self.assertEqual(found, code, printed)
                for kind, names in (("FAULT", faults), ("look ", looks)):
                    said = [line for line in printed.split("\n") if line.startswith(kind) and "no MAP.md" in line]
                    self.assertEqual([line.split(":")[0].split("/")[-1] for line in said], names, printed)

    def test_a_needed_map_that_is_there_passes(self):
        self.assertEqual(check(needs_map=("skills/write-letters",))[0], 0)

    def test_a_folder_named_as_needing_a_map_must_hold_a_skill(self):
        code, printed = check(needs_map=("skills/write-leters",))
        self.assertEqual(code, 2, printed)
        self.assertIn("write-leters", printed)

    def test_a_skill_longer_than_a_compaction_gives_back_is_a_fault(self):
        for words, code in ((2900, 0), (3100, 1)):
            with self.subTest(words):
                found, printed = check([(SKILL_FILE, "Say what to do", "word " * words + "Say what to do")])
                self.assertEqual(found, code, printed)
                self.assertEqual(printed.count("tokens over 5000"), code, printed)

    def test_a_map_of_another_shape_is_read_by_its_headings(self):
        cases = {
            "0 faults, 0 to look at": WIDE_MAP,
            "points to nothing: 'Pick someone'": WIDE_MAP.replace(": Pick the readers", ": Pick someone"),
            "names a test that is not there": WIDE_MAP.replace("vague-subject", "clear-subject"),
            "matches no heading": WIDE_MAP.replace("| Pick the readers |", "| Pick a reader |"),
            "no column for tests": WIDE_MAP.replace("| Tests |", "| Cases |"),
        }
        for expected, wide_map in cases.items():
            with self.subTest(expected):
                self.assertIn(expected, check([(MAP_FILE, MAP, wide_map)])[1])

    def test_a_description_is_held_to_its_limit(self):
        for length, code, expected in (
            (499, 0, "0 faults, 0 to look at"),
            (500, 0, "not under 500"),
            (1000, 0, "not under 500"),
            (1001, 1, "over 1000"),
        ):
            with self.subTest(length):
                found, printed = check([(SKILL_FILE, "How to write a letter.", "x" * length)])
                self.assertEqual(found, code, printed)
                self.assertIn(expected, printed)

    def test_an_unknown_bracketed_section_is_only_to_look_at(self):
        code, printed = check([(SKILL_FILE, "(Pick the readers, step 2)", "(Choose a reader)")])
        self.assertEqual(code, 0, printed)
        self.assertIn("'(Choose a reader)' is no section", printed)


if __name__ == "__main__":
    unittest.main()
