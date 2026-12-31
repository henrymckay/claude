"""Tests for show_plugin.py, each on the small plugin check_skill.py is tested on.

python3 test_show_plugin.py
"""

import contextlib
import io
import unittest
from pathlib import Path

import show_plugin
from test_check_skill import FILES, MAP_FILE, SKILL_FILE, WIDE_MAP, run

DESCRIPTION = 'description: How to write a letter. Load it before "write to the council".'
PLUGIN = FILES | {
    ".claude-plugin/plugin.json": '{"name": "post", "version": "1.2.0", "description": "Write and send letters."}',
    "agents/proof-reader.md": "---\nname: proof-reader\ndescription: Reads a letter. Changes nothing.\n---\nRead it.\n",
    "hooks/context.md": "# Start-up text\n\n- **`write-letters`** before any letter.\n- `post`: `write-letters`\n",
    "hooks/hooks.json": '{"hooks": {"SessionStart": [], "Stop": []}}',
    "hooks/start.sh": "#!/bin/sh\n# Print the start-up text. context.md holds it.\ncat context.md\n",
    "scripts/post.py": '#!/usr/bin/env python3\n"""Send a letter.\n\nUsage.\n"""\n',
    SKILL_FILE: FILES[SKILL_FILE].replace("description: How to write a letter.", DESCRIPTION),
}


def show(files, *in_full):
    """The exit code and output for a plugin made of these files."""
    return run(files, lambda folder: show_plugin.main(folder, in_full))


class ShowPlugin(unittest.TestCase):
    def assert_shows(self, printed, *expected):
        for line in expected:
            with self.subTest(line):
                self.assertIn(line, printed)

    def test_the_parts_come_in_the_order_the_owner_reads_them(self):
        code, printed = show(PLUGIN)
        self.assertEqual(code, 0, printed)
        self.assertEqual(
            [line for line in printed.split("\n") if line.startswith(("# ", "## "))],
            [
                "# `post` 1.2.0",
                "## What is in it",
                "## What each skill does",
                "## Removed or reversed since the version you have",
                "## Worth reading in full",
                "## Left for you to choose",
            ],
        )

    def test_each_file_is_described_in_its_own_words(self):
        self.assert_shows(
            show(PLUGIN)[1],
            "Write and send letters.",
            "`proof-reader.md` (12 words): Reads a letter.\n",
            "`context.md` (11 words): Start-up text\n",
            "`hooks.json`: runs at SessionStart, Stop\n",
            "`start.sh`: Print the start-up text.\n",
            "`post.py`: Send a letter.\n",
            "`write-letters/`: How to write a letter.\n",
            "`tone.md` (10 words, tested: no): Sets the tone\n",
        )

    def test_a_skill_shows_what_loads_it_and_what_its_sections_do(self):
        printed = show(PLUGIN)[1]
        self.assert_shows(
            printed,
            '**Loads on its description**: Load it before "write to the council".\n',
            "**Loads on the start-up text**: before any letter.\n",
            "| Write the subject | Says | `vague-subject` |  |",
            "| Pick the readers | Picks | no |  |",
        )
        self.assertEqual(printed.count("start-up text**"), 1, printed)

    def test_a_map_of_another_shape_is_read_by_its_headings(self):
        self.assert_shows(
            show(PLUGIN | {MAP_FILE: WIDE_MAP})[1],
            "| Write the subject | Says | `vague-subject` |  |",
            "| `references/tone.md`: Set the tone | Sets the tone | no |  |",
            "`tone.md` (10 words): `SKILL.md`, Write the subject, says when.",
        )

    def test_a_hooks_file_is_described_where_its_name_opens_a_sentence(self):
        said = "`context.md` says when to load each skill, e.g. Monday's. After each reply a small model reads it."
        hooks = f'{{"description": "{said}", "hooks": {{"Stop": []}}}}'
        self.assert_shows(
            show(PLUGIN | {"hooks/hooks.json": hooks})[1],
            "`context.md` (11 words): says when to load each skill, e.g. Monday's.\n",
            "`hooks.json`: runs at Stop. After each reply a small model reads it.\n",
            "`start.sh`: Print the start-up text.\n",
        )

    def test_hooks_and_servers_are_named_wherever_they_are_declared(self):
        manifest = '{"name": "post", "hooks": {"Stop": []}, "mcpServers": "./servers.json"}'
        for expected, files in {
            "settings; connects to ./servers.json; runs at Stop\n": {".claude-plugin/plugin.json": manifest},
            "`.mcp.json`: connects to stamps\n": {".mcp.json": '{"stamps": {"command": "stamps"}}'},
            "`.mcp.json`: connects to parcels\n": {".mcp.json": '{"mcpServers": {"parcels": {}}}'},
        }.items():
            with self.subTest(expected):
                self.assertIn(expected, show(files)[1])

    def test_a_link_is_named_and_not_followed(self):
        def show_linked(folder):
            Path(folder, "skills", "old-letters").symlink_to("write-letters")
            return show_plugin.main(folder)

        printed = run(PLUGIN, show_linked)[1]
        self.assertIn("`old-letters`: a link to `write-letters`, not followed\n", printed)

    def test_a_skill_only_the_user_starts_is_not_said_to_load_by_its_description(self):
        skill = PLUGIN[SKILL_FILE].replace("---\n", "---\ndisable-model-invocation: true\n", 1)
        printed = show(PLUGIN | {SKILL_FILE: skill})[1]
        self.assertIn("**Loads only when you type its name**, `write-letters`", printed)
        self.assertNotIn("Loads on its description", printed)

    def test_a_named_case_that_is_not_there_is_marked(self):
        printed = show({name: text for name, text in PLUGIN.items() if not name.startswith("evals/")})[1]
        self.assertIn("| Write the subject | Says | `vague-subject` (missing) |  |", printed)
        self.assertEqual(printed.count('"Tested" names the case'), 1, printed)

    def test_a_size_stands_beside_its_limit(self):
        self.assertRegex(show(PLUGIN)[1], r"about \d+ tokens when it loads, of 5,000 at most\n")

    def test_a_case_is_named_and_never_opened(self):
        printed = show(PLUGIN | {"evals/results/run-1/prompt.md": "old"})[1]
        self.assertIn("`evals/`: the test cases `vague-subject`\n", printed)
        self.assertNotIn("never read", printed)

    def test_a_section_asked_for_is_marked_and_quoted_to_its_end(self):
        code, printed = show(PLUGIN, "write-letters: Write the subject", "write-letters: Set the tone")
        self.assertEqual(code, 0, printed)
        self.assert_shows(printed, "| Write the subject | Says | `vague-subject` | yes, below |", "> ## Not a heading")
        self.assertIn("| Set the tone, in `tone.md` | Sets the tone | no | yes, below |", printed)
        self.assertIn("### `write-letters`: Set the tone\n\n> `SKILL.md`, Write the subject, says when.\n", printed)
        self.assertNotIn("> ## Pick the readers", printed)

    def test_a_section_that_is_not_there_stops_the_view(self):
        for asked in ("write-letters: Write the title", "send-post: Buy a stamp", "write-letters"):
            with self.subTest(asked):
                self.assertEqual(show(PLUGIN, asked), (2, f"no such section: {asked}\n"))

    def test_what_a_plugin_lacks_is_said(self):
        for expected, files in {
            "It has no `MAP.md`": {name: text for name, text in PLUGIN.items() if name != MAP_FILE},
            "| Pick the readers | not said | not said |  |": {SKILL_FILE: PLUGIN[SKILL_FILE]},
            "No `plugin.json` says what it is for.": {SKILL_FILE: PLUGIN[SKILL_FILE]},
            "No skills.": {"hooks/hooks.json": "{"},
            "`hooks.json`: runs at nothing that can be read": {"hooks/hooks.json": "{"},
            "`letters/`: not said": {"letters/first.md": "Dear all."},
            "`logo.svg`: not said": {"assets/logo.svg": "<svg/>"},
            "`long.py`: not said": {"scripts/long.py": "# A comment.\n" * 40 + "import os\n"},
        }.items():
            with self.subTest(expected):
                code, printed = show(files)
                self.assertEqual(code, 0, printed)
                self.assertIn(expected, printed)

    def test_a_folder_that_is_not_there_is_an_error(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(show_plugin.main("/no/such/plugin"), 2)


if __name__ == "__main__":
    unittest.main()
