"""Check that each skill's headings match its MAP.md and that every pointer lands.

    python3 check_skill.py <plugin, skill or marketplace folder>... [--needs-map <folder>...]

Prints each fault, then things to look at, then the words in each file, with the
tokens and the description's length of each SKILL.md. Exits 1 where there is a
fault, a SKILL.md or a description over its limit included. A missing MAP.md is a
fault for each skill in a folder after --needs-map, and only to look at elsewhere,
since the files do not say whose a skill is or whether anyone is editing it. It
reads Markdown only, changes nothing and never opens a file under evals/.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# What a compaction gives back of each loaded skill (Claude Code docs, 2026-12).
TOKEN_LIMIT = 5000
# The mean `claude plugin details` 2.1.358 gives over 31 skills, each within 6%.
CHARACTERS_PER_TOKEN = 3
# The length a description aims for, and the one it never passes.
DESCRIPTION_AIM, DESCRIPTION_LIMIT = 500, 1000
# What the heading of each map column the checks read says, whatever the map's shape.
COLUMNS = {"section": r"\bsection", "elsewhere": r"\bnot (?:here|hold)\b", "tests": r"\btests?\b"}
SKIPPED = {"evals", "node_modules", "__pycache__"}
FILE_POINTER = re.compile(
    r"^(?:\$\{CLAUDE_(?:SKILL_DIR|PLUGIN_ROOT)\}/)?"
    r"((?:[\w.-]+/)*(?:references|scripts|assets|agents|hooks|skills)/[\w./-]+\.\w+)$"
)
NAMED_SECTION = re.compile(r"`([\w./-]+)`, ([A-Z][^`|\n]*)")
BRACKETED_SECTION = re.compile(r"\(([A-Z][A-Za-z' -]{3,60}?)(?:, (?:step|question) \d+)?\)")


def left_out(path, shown=()):
    """Whether a path is a link or, where its name is not in shown, hidden or in SKIPPED."""
    return path.is_symlink() or (path.name not in shown and (path.name.startswith(".") or path.name in SKIPPED))


def walk(folder):
    """Every file under a folder, if it is there, without what is left out."""
    for path in sorted(folder.iterdir()) if folder.is_dir() else []:
        if not left_out(path):
            yield from walk(path) if path.is_dir() else [path]


def prose(text):
    """The text with its fenced blocks and frontmatter blanked, so line numbers hold."""
    fenced, front, lines = False, text.startswith("---\n"), []
    for number, line in enumerate(text.split("\n")):
        if front:
            front = number == 0 or line != "---"
            lines.append("")
        elif line.lstrip().startswith("```"):
            fenced = not fenced
            lines.append("")
        else:
            lines.append("" if fenced else line)
    return "\n".join(lines)


def numbered_headings(path):
    """(line number from 0, level, title) of each heading, in order."""
    marks = [re.match(r"(#{1,6}) (.+?)\s*$", line) for line in prose(path.read_text("utf-8")).split("\n")]
    return [(number, len(mark[1]), mark[2]) for number, mark in enumerate(marks) if mark]


def headings(path):
    """(level, title) of each heading, in order."""
    return [(level, title) for _, level, title in numbered_headings(path)]


def titles(path):
    return [title for _, title in headings(path)] if path and path.is_file() else []


def read_map(map_file, columns=COLUMNS):
    """(rows, missing): each row as a dict of the columns, found by their headings, and the columns the map lacks."""
    lines = [line for line in prose(map_file.read_text("utf-8")).split("\n") if line.startswith("|")]
    header, *cells = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines] or [[]]
    places = {
        column: next((place for place, title in enumerate(header) if re.search(wanted, title, re.IGNORECASE)), None)
        for column, wanted in columns.items()
    }
    found = {column: place for column, place in places.items() if place is not None}
    blank = dict.fromkeys(columns, "")
    rows = [blank | {column: row[place] for column, place in found.items() if place < len(row)} for row in cells[1:]]
    return rows, [column for column in columns if column not in found]


def plugin_of(path):
    """The plugin folder a file sits in, or None for a skill in no plugin."""
    return next((up for up in path.parents if (up / ".claude-plugin" / "plugin.json").is_file()), None)


def plugin_name(plugin):
    """The name a plugin's manifest gives it."""
    return json.loads((plugin / ".claude-plugin" / "plugin.json").read_text("utf-8")).get("name", plugin.name)


def lands(pointer, source):
    """Whether a file pointer resolves from the file, its skill, its plugin or the folder above."""
    bases = [source.parent, *list(source.parents)[1:6]]
    return any((base / pointer).exists() for base in bases)


def check_order(skill, map_rows):
    """Faults between a skill's headings and files and the rows of its map."""
    found = headings(skill)
    sections = [row["section"] for row in map_rows]
    names = [re.sub(r" \(opening\)$", "", section) for section in sections if section and "`" not in section]
    # A row may stand for the frontmatter's description, which comes before every heading.
    known = ["Description", *(title for _, title in found)]
    needed = [title for level, title in found if level <= 2]
    yield from (f"no row for the section '{title}'" for title in needed if title not in names)
    yield from (f"the row '{name}' matches no heading" for name in names if name not in known)
    placed = [known.index(name) for name in names if name in known]
    if placed != sorted(placed):
        yield "the rows are not in the order of the headings"
    files = {section.split("`")[1] for section in sections if "`" in section}
    held = {str(path.relative_to(skill.parent)) for path in walk(skill.parent)} - {"SKILL.md", "MAP.md"}
    yield from (f"no row for the file {name}" for name in sorted(held - files))
    yield from (f"the row for {name} matches no file" for name in sorted(files - held))


def check_boundaries(skill, map_rows, skills):
    """Faults in what the map sends elsewhere: each item ends ': <where>'."""
    files = [skill, *(path for path in walk(skill.parent / "references") if path.suffix == ".md")]
    own = sorted((title for path in files for title in titles(path)), key=len, reverse=True)
    for row in map_rows:
        for item in re.split(r"[.;]\s+", row["elsewhere"]):
            left = item.rpartition(": ")[2] if ": " in item else ""
            for name in re.findall(r"`([^`]+)`", left):
                path = skills.get(name) or skill.parent / name
                sections = sorted(titles(path), key=len, reverse=True)
                section = "|".join(map(re.escape, sections)) if sections else r"[A-Z][^,`]*"
                part = rf"(?:{section}|(?:step|question) \d+)"
                left = re.sub(rf"`{re.escape(name)}`(?:'s )?(?:(?:, | and ){part})*", "", left)
            for title in own:
                left = left.replace(title, "")
            left = re.sub(r"\band\b|[\s,.]+", " ", left).strip()
            if left:
                yield f"row '{row['section']}' points to nothing: '{left}'"


def missing_tests(skill, cell):
    """The cases and files a map's Tests cell names that are not there."""
    plugin = plugin_of(skill) or skill.parent
    cases = {path.stem for evals in plugin.glob("evals") for path in evals.rglob("*") if "results" not in path.parts}
    return [
        name for name in re.findall(r"`([^`]+)`", cell) if name not in cases and not (skill.parent / name).is_file()
    ]


def check_tests(skill, map_rows):
    """Faults in the map's Tests column: a named case or file that is not there."""
    for row in map_rows:
        for name in missing_tests(skill, row["tests"]):
            yield f"row '{row['section']}' names a test that is not there: {name}"


def check_pointers(source, skills):
    """(faults, things to look at) for the pointers in one Markdown file."""
    plugin = plugin_of(source)
    skill = next((up / "SKILL.md" for up in source.parents if (up / "SKILL.md").is_file()), None)
    near = {"SKILL.md": skill, "MAP.md": skill and skill.parent / "MAP.md"}
    inside = [skill] if skill else [path for path in skills.values() if plugin in path.parents]
    own = [title for path in [*inside, source] for title in titles(path)]
    agents = {path.stem for path in (plugin / "agents").glob("*.md")} if plugin else set()
    prefix = plugin_name(plugin) if plugin else None
    local = {name for name, path in skills.items() if plugin and plugin in path.parents}
    faults, looks = [], []
    for number, line in enumerate(prose(source.read_text("utf-8")).split("\n"), 1):
        spans = re.findall(r"`([^`]+)`", line)
        beside = [skills[span] for span in spans if span in skills]
        elsewhere = {file for name, file in re.findall(r"`([\w-]+)`'s `([^`]+)`", line) if name not in skills}
        for span in spans:
            pointer = FILE_POINTER.match(span)
            found = pointer and (
                lands(pointer[1], source) or any((path.parent / pointer[1]).exists() for path in beside)
            )
            if pointer and not found and span not in elsewhere:
                faults.append(f"{number}: no such file: {span}")
            owner, _, name = span.partition(":")
            if owner == prefix and re.fullmatch(r"[\w-]+", name) and name not in agents | local:
                faults.append(f"{number}: no such skill or agent: {span}")
        for link in re.findall(r"\]\(([^)#\s]+)[^)]*\)", line):
            if re.match(r"[\w./-]+$", link) and not (source.parent / link).exists():
                faults.append(f"{number}: no such file: {link}")
        for name, section in NAMED_SECTION.findall(line) if source.name != "MAP.md" else []:
            path = (
                skills.get(name)
                or near.get(name)
                or next(
                    (
                        base / name
                        for base in list(source.parents)[:6]
                        if name.endswith(".md") and (base / name).is_file()
                    ),
                    None,
                )
            )
            start = re.split(r"[,.;:)]", section)[0]
            if (
                path
                and not section.startswith(tuple(titles(path)))
                and not any(title.startswith(start) for title in titles(path))
            ):
                faults.append(f"{number}: {name} has no section '{start}'")
        for section in BRACKETED_SECTION.findall(line):
            if section not in own and not any(section in titles(path) for path in beside):
                looks.append(f"{number}: '({section})' is no section of this skill")
    return faults, looks


def description(skill):
    """The description's text, folded as Claude Code reads it."""
    front = re.match(r"---\n(.*?)\n---", skill.read_text("utf-8"), re.DOTALL)
    found = front and re.search(r"^description:[ \t]*[>|]?-?[ \t]*(.*?)(?=\n\S|\Z)", front[1], re.DOTALL | re.MULTILINE)
    return " ".join(found[1].split()) if found else ""


def tokens(skill):
    """Roughly the tokens Claude reads when the skill loads, its frontmatter left out."""
    body = re.sub(r"\A---\n.*?\n---\n", "", skill.read_text("utf-8"), flags=re.DOTALL)
    return round(len(body) / CHARACTERS_PER_TOKEN)


def main(folders, needs_map=()):
    files = [path for folder in folders for path in walk(Path(folder).resolve()) if path.suffix == ".md"]
    skills = {path.parent.name: path for path in files if path.name == "SKILL.md"}
    if not skills:
        print("no SKILL.md found")
        return 2
    mapped = [Path(folder).resolve() for folder in needs_map]
    if empty := [folder for folder in mapped if not any(folder in path.parents for path in skills.values())]:
        print(*(f"no SKILL.md checked in {folder}, named after --needs-map" for folder in empty), sep="\n")
        return 2
    faults, looks = [], []
    for skill in skills.values():
        map_file = skill.parent / "MAP.md"
        length = len(description(skill))
        if not length:
            faults.append(f"{skill}: no description")
        elif length > DESCRIPTION_LIMIT:
            faults.append(f"{skill}: a description of {length} characters, over {DESCRIPTION_LIMIT}")
        elif length >= DESCRIPTION_AIM:
            looks.append(f"{skill}: a description of {length} characters, not under {DESCRIPTION_AIM}")
        if (over := tokens(skill) - TOKEN_LIMIT) > 0:
            faults.append(f"{skill}: about {over} tokens over {TOKEN_LIMIT}; shorten it, but cut no rule to fit")
        if not map_file.is_file():
            if any(folder in skill.parents for folder in mapped):
                faults.append(f"{skill.parent}: no MAP.md, which the user reviews the skill from")
            else:
                looks.append(f"{skill.parent}: no MAP.md; draw one if the skill is the user's own and you changed it")
            continue
        table, missing = read_map(map_file)
        looks += [f"{map_file}: no column for {column}, so it went unchecked" for column in missing]
        checks = [check_order(skill, table), check_boundaries(skill, table, skills), check_tests(skill, table)]
        faults += [f"{map_file}: {fault}" for check in checks for fault in check]
    for source in files:
        bad, doubtful = check_pointers(source, skills)
        faults += [f"{source}:{fault}" for fault in bad]
        looks += [f"{source}:{look}" for look in doubtful]
    here = f"{Path.cwd().resolve()}/"
    print(*(f"FAULT {fault}".replace(here, "") for fault in faults), sep="\n", end="\n" if faults else "")
    print(*(f"look  {look}".replace(here, "") for look in looks), sep="\n", end="\n" if looks else "")
    for source in files:
        length = (
            f", about {tokens(source)} tokens, description {len(description(source))} characters"
            if source.name == "SKILL.md"
            else ""
        )
        print(f"{len(source.read_text('utf-8').split()):6} {source}{length}".replace(here, ""))
    print(f"{len(faults)} faults, {len(looks)} to look at, {len(skills)} skills")
    return 1 if faults else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="+", metavar="folder")
    parser.add_argument("--needs-map", nargs="*", action="extend", default=[], metavar="folder")
    given = parser.parse_args()
    sys.exit(main(given.folders, given.needs_map))
