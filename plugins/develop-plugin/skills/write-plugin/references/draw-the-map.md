# Draw the map

How a split is judged, planned and reworked, and the form of the `MAP.md` that records it, kept out of `SKILL.md` so that ordinary work pays nothing for it.
The plugins' split is written in their manifests' descriptions, the skills' in the opening lines of their maps and the sections' in the rows.

**The signs of a wrong split** (what to do about one: `SKILL.md`, Give each job one home):

- a **plugin** that cannot be described without naming another's job;
- a **skill** that claims another's request and brings nothing different to it; whose sections serve two purposes; or whose reference answers a request of its own;
- a **section** that does two jobs, or holds a rule said twice or with no clear home.

The form of a map:

```markdown
# Map of <skill>

<What it is for, the moment it loads, and what a neighbour takes instead.>

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Write the subject | Says what the reader must do and by when, never only the topic | Who receives it: Pick the readers | `vague-subject` |
```

**To draw it:**

- **Draw the split before any text, from the need**: list the jobs, give each one home and leave none without; the jobs set their number, never a target.
- **Order the sections** with what matters most first, no term used before it is explained, and one that draws the others together last.
- **Give each section a row, by its exact heading and in order**, the title standing for the opening, then each reference, script or asset.
- **Say in one plain line what Claude does differently because of it**, never what it is about, so the user can review the skill from the map alone; a section with nothing to say there is one to cut, once each rule in it may go.
- **Name under Not here what a reader might look for in this section**, and the one that has it.
- **Name the kept cases that check it**, or write "untested".

**To rework or tidy a skill, start from its rules, not its headings**: list them all (`SKILL.md`, Change it and lose nothing, step 2), draw the map afresh, place each rule under one row, then write each section whole.
Asked for something smaller, rework only the sections it touches and say what reworking the rest would mend.

**To shorten one**, take out general advice (`SKILL.md`, Choose what it holds, says when), then repeats, stale facts and loose wording; only if it is still over its limit, or the skills that load together pass the 25,000 tokens a compaction gives back for all of them (Claude Code docs, 2026-12), move what one moment needs to a reference, each exception staying beside its rule, or it is read after the mistake it prevents.
Where only a rule is left to cut, stop short, and say by how much and what would have to go.
