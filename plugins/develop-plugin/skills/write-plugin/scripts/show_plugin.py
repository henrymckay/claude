"""Print what a plugin holds, as the view its owner approves it from.

    python3 show_plugin.py <plugin folder> [--in-full "<skill>: <section>"]...

Prints Markdown in the order the owner reads it: the folder tree and what each thing
does, what loads each skill and what its sections do, then headings for the parts no
file holds. Each line is taken from the files, so that it claims nothing they do not, and
"not said" marks what none of them says. It changes nothing, and under evals/ it reads the cases' names and opens none.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import check_skill

# What each standard folder of a plugin is for (Claude Code docs, 2026-12).
FOLDERS = {
    ".claude-plugin": "how Claude Code knows the plugin",
    "agents": "helpers Claude hands a job to, each starting afresh",
    "assets": "files a skill copies or fills in",
    "commands": "what the user runs by name",
    "hooks": "what Claude Code runs by itself at set moments",
    "references": "read only at the step that needs them",
    "scripts": "programs a skill runs",
    "skills": "methods Claude loads when the work calls for them",
}
FILES = {
    "MAP.md": "what each section is for",
    "SKILL.md": "the skill itself",
    "plugin.json": "what Claude Code installs it by: its name, version and settings",
}
# The JSON files whose keys say what they do: what to say, and where the keys are.
KEYED = {
    ".lsp.json": ("brings the language servers", "lspServers"),
    ".mcp.json": ("connects to", "mcpServers"),
    "hooks.json": ("runs at", "hooks"),
}
# What check_skill.py passes over and the tree shows.
SHOWN = {".claude-plugin", ".lsp.json", ".mcp.json", "evals"}
COLUMNS = check_skill.COLUMNS | {"does": r"gets claude to do|\badds\b|\bdoes\b(?! not)"}
NOT_SAID = "not said"
WORTH_READING = "the few sections on money, safety, merging or what the owner corrected before"


def sentences(text):
    """The sentences of a passage, each on one line, without its bold."""
    # A sentence may open with a file's name, in lower case, and none ends at "e.g." or "i.e.".
    ends = r"(?<=[.!?])(?<!e\.g\.|i\.e\.)\s+(?=[\"'`(A-Z]|[\w-]+\.\w)"
    return re.split(ends, " ".join(text.replace("**", "").split()))


def split_sentence(text):
    """(the first sentence, the rest) of a passage on one line, without its bold."""
    first, *rest = sentences(text)
    return first, " ".join(rest)


def read_json(path):
    """The object a JSON file holds, empty where the file is missing or broken."""
    try:
        found = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def names_in(found, key):
    """What a JSON object lists under a key, or at its top where it lacks the key; a path stands for its file."""
    held = found.get(key, found)
    if isinstance(held, dict):
        return [name for name, value in held.items() if isinstance(value, (dict, list))]
    return [each for each in (held if isinstance(held, list) else [held]) if isinstance(each, str)]


def hook_text(path):
    """What the description in the `hooks.json` beside a file says of it: the sentences its name opens, or the rest."""
    told = sentences(str(read_json(path.with_name("hooks.json")).get("description", "")))
    if path.name != "hooks.json":
        mark = f"`{path.name}` "
        return " ".join(each[len(mark) :] for each in told if each.startswith(mark))
    marks = tuple(f"`{each.name}` " for each in path.parent.iterdir())
    return " ".join(each for each in told if not each.startswith(marks))


def described(path):
    """The description in a Markdown file's frontmatter, without its quotes."""
    return check_skill.description(path).strip("\"'")


def opening(path):
    """The first thing a file says of itself: a description, a docstring, a comment, or the prose under a title."""
    try:
        text = path.read_text("utf-8")
    except ValueError:
        return ""
    if path.suffix == ".py":
        docstring = re.match(r'(?:#[^\n]*\n|\s)*"""(.+?)(?:\n\n|""")', text, re.DOTALL)
        return docstring[1] if docstring else ""
    if path.suffix != ".md":
        comment = re.match(r"(?:#!.*\n)?((?:[ \t]*(?:#|//).*\n)+)", text)
        return re.sub(r"(?m)^[ \t]*(?:#|//)+", "", comment[1]) if comment else ""
    blocks = [block.strip() for block in check_skill.prose(text).split("\n\n") if block.strip()]
    first = next((block for block in blocks if not block.startswith("#")), "")
    is_prose = not re.match(r"[-*+>|] |\||\d+\. ", first)
    return described(path) or (first if first and is_prose else "".join(blocks[:1]).lstrip("# "))


def cases(evals):
    """The names of the test cases in an evals folder, none of them opened."""
    files = [path for name in ("prompt.md", "case.yaml") for path in evals.rglob(name) if "results" not in path.parts]
    return sorted({path.parent.name for path in files})


def tested(skill, cell):
    """What a map's Tests cell says, for the owner: no, or by which cases, each marked where it is missing."""
    missing = check_skill.missing_tests(skill, cell)
    marked = re.sub(r"`([^`]+)`", lambda name: name[0] + " (missing)" * (name[1] in missing), cell)
    return "no" if cell == "untested" else NOT_SAID if cell in ("", "—") else marked


def map_rows(skill):
    """(rows for sections, {file: its row}) from a skill's map, both empty where it has none."""
    map_file = skill.parent / "MAP.md"
    sections, files = [], {}
    for row in check_skill.read_map(map_file, COLUMNS)[0] if map_file.is_file() else []:
        row = row | {"tests": tested(skill, row["tests"])}
        if name := re.fullmatch(r"`([^`]+)`", row["section"]):
            files[skill.parent / name[1]] = row
        else:
            sections.append(row)
    return sections, files


def what_it_does(path, row):
    """A line on a file or folder, from its map row where it has one, else from the file."""
    if path.name == "evals":
        return f"the test cases {', '.join(f'`{name}`' for name in cases(path)) or 'to come'}"
    if path.is_dir():
        skill = path / "SKILL.md"
        return split_sentence(described(skill))[0] if skill.is_file() else FOLDERS.get(path.name)
    if path.name in KEYED:
        does, key = KEYED[path.name]
        names = ", ".join(names_in(read_json(path), key)) or "nothing that can be read"
        return ". ".join(filter(None, [f"{does} {names}", path.name == "hooks.json" and hook_text(path)]))
    if path.name == "plugin.json":
        found = read_json(path)
        held = [f"{does} {', '.join(names_in(found, key))}" for does, key in KEYED.values() if key in found]
        return "; ".join([FILES[path.name], *held])
    return row.get("does") or hook_text(path) or FILES.get(path.name) or split_sentence(opening(path))[0]


def tree(folder, rows, depth=0):
    """A nested line for each file and folder under a folder, hidden and generated ones left out."""
    kept = [path for path in folder.iterdir() if path.is_symlink() or not check_skill.left_out(path, SHOWN)]
    for path in sorted(kept, key=lambda path: (path.name != "SKILL.md", path.name)):
        if path.is_symlink():
            yield f"{'  ' * depth}- `{path.name}`: a link to `{path.readlink()}`, not followed"
            continue
        row = rows.get(path, {})
        notes = [f"{len(path.read_text('utf-8').split()):,} words"] if path.suffix == ".md" and path.is_file() else []
        verdict = row.get("tests", NOT_SAID)
        notes += [f"tested: {verdict}"] if verdict != NOT_SAID else []
        noted = f" ({', '.join(notes)})" if notes else ""
        does = what_it_does(path, row) or NOT_SAID
        slash = "/" if path.is_dir() else ""
        yield f"{'  ' * depth}- `{path.name}{slash}`{noted}: {does}"
        if path.is_dir() and path.name != "evals":
            yield from tree(path, rows, depth + 1)


def startup_lines(plugin, name):
    """What the plugin's start-up text says of a skill: the list items that open with its name."""
    item = re.compile(rf"^[-*] \**`(?:[\w-]+:)?{re.escape(name)}`\**[,:]?\s*(.+)$", re.MULTILINE)
    return [line for path in sorted(plugin.glob("hooks/**/*.md")) for line in item.findall(path.read_text("utf-8"))]


def user_starts(skill):
    """Whether only the user can start a skill, as its frontmatter may say."""
    return bool(re.match(r"---\n(?:(?!---\n).*\n)*?disable-model-invocation:[ \t]*true\b", skill.read_text("utf-8")))


def find_section(skill, title):
    """(file, text without its heading) of a section of the skill or of a reference; None where none has that title."""
    for path in [skill, *sorted((skill.parent / "references").glob("**/*.md"))]:
        found = check_skill.numbered_headings(path)
        for place, (start, level, name) in enumerate(found):
            if name == title:
                # A title's own text ends at the first section, not with the file.
                end = next((number for number, below, _ in found[place + 1 :] if below <= max(level, 2)), None)
                return path, "\n".join(path.read_text("utf-8").split("\n")[start + 1 : end]).strip()
    return None


def show_skill(plugin, skill, asked):
    """The part of the view for one skill: its size, what loads it and a table of its sections.

    asked gives the file of each section printed in full, by (skill, title).
    """
    name = skill.parent.name
    sections, files = map_rows(skill)
    words = len(skill.read_text("utf-8").split())
    size = f"about {check_skill.tokens(skill):,} tokens when it loads, of {check_skill.TOKEN_LIMIT:,} at most"
    yield f"### `{name}`: {words:,} words, {size}\n"
    said = described(skill)
    if user_starts(skill):
        yield f"**Loads only when you type its name**, `{name}`: Claude never loads it by itself.\n"
    else:
        yield f"**Loads on its description**: {split_sentence(said)[1] or said or NOT_SAID}\n"
    yield from (f"**Loads on the start-up text**: {line}\n" for line in startup_lines(plugin, name))
    if not sections:
        yield "It has no `MAP.md`, so no file says what a section gets Claude to do or whether it is tested.\n"
        titles = [title for level, title in check_skill.headings(skill) if level <= 2]
        sections = [{"section": title, "does": "", "tests": NOT_SAID} for title in titles]
    full = {title: path for (owner, title), path in asked.items() if owner == name}
    listed = {row["section"] for row in sections}
    blank = {"does": "", "tests": NOT_SAID}
    inner = [
        files.get(path, blank) | {"section": f"{title}, in `{path.name}`"}
        for title, path in full.items()
        if title not in listed
    ]
    yield "| Section | What it gets Claude to do | Tested | Read in full |\n|---|---|---|---|"
    for row in [*sections, *inner]:
        below = "yes, below" if row in inner or row["section"] in full else ""
        yield f"| {row['section']} | {row['does'] or NOT_SAID} | {row['tests']} | {below} |"
    yield ""


def main(folder, in_full=()):
    plugin = Path(folder).resolve()
    if not plugin.is_dir():
        print(f"no such folder: {folder}")
        return 2
    skills = {path.parent.name: path for path in check_skill.walk(plugin) if path.name == "SKILL.md"}
    asked = [tuple(each.split(": ", 1)) for each in in_full]
    found = {key: find_section(skills[key[0]], key[-1]) if key[0] in skills else None for key in asked}
    if missing := [": ".join(key) for key, section in found.items() if section is None]:
        print(*(f"no such section: {each}" for each in missing), sep="\n")
        return 2
    manifest = read_json(plugin / ".claude-plugin" / "plugin.json")
    rows = {path: row for skill in skills.values() for path, row in map_rows(skill)[1].items()}
    print(f"# `{manifest.get('name', plugin.name)}` {manifest.get('version', '(no version)')}\n")
    print(f"{manifest.get('description', 'No `plugin.json` says what it is for.')}\n")
    print("## What is in it\n")
    print('"Tested" names the case that checks a thing, never whether the case passed when it last ran.\n')
    print(*tree(plugin, rows), sep="\n", end="\n\n")
    print("## What each skill does\n")
    files = {key: path for key, (path, _) in found.items()}
    shown = [line for skill in skills.values() for line in show_skill(plugin, skill, files)]
    print(*shown or ["No skills.\n"], sep="\n")
    print("## Removed or reversed since the version you have\n\n_To fill in, each with its reason._\n")
    print("## Worth reading in full\n")
    full = [f"### `{name}`: {title}\n\n{re.sub('(?m)^', '> ', text)}\n" for (name, title), (_, text) in found.items()]
    print(*full or [f'_To fill in: {WORTH_READING}, each by `--in-full "<skill>: <section>"`._\n'], sep="\n")
    print(
        "## Left for you to choose\n\n_To fill in last, since these rest on all above, each with a recommended answer._"
    )
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder")
    parser.add_argument("--in-full", action="append", default=[], metavar='"<skill>: <section>"')
    given = parser.parse_args()
    sys.exit(main(given.folder, given.in_full))
