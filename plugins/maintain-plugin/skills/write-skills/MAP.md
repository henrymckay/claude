# Map of write-skills

How one skill is written and changed; it loads before the first edit to a `SKILL.md`, its references or a skill description.
Limit: 3,000 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Write skills (opening) | Asks before restyling somebody's skill, and keeps these conventions when another authoring plugin disagrees. | What it layers on, the three common mistakes, the ask-first caveat, the split with other authoring plugins | How an improvement is run: `review-plugin` | 280 | `trigger-write-skills` |
| Change a skill | Edits the owning section whole, then accounts for every old rule instead of adding a line. | The steps of an edit, the only grounds for dropping a rule, when general advice may go, telling the user what was left out or stays untested | Judging and reproducing an issue, tests, separate agents: `review-plugin`, Settle an issue | 400 | `tidy-keeps-every-exception` |
| Keep a map | Writes and keeps a `MAP.md` that sends the next edit to the right section. | The map's form, what each column means, when a section may go, when a repo gets one | What any one skill's sections hold: that skill's `MAP.md` | 190 | untested |
| Keep it to size | Shortens by cutting words, and stops short of a length that would cost a rule. | The 3,000-word limit and its reason, when detail moves to a reference or an agent's file | A description's limit: Write the description; an always-on file's: `write-markdown` | 150 | `tidy-keeps-every-exception` |
| Choose what goes in | Keeps out new advice Claude follows anyway, says so, and runs each claim before it ships. | The default test for what goes in and its control, one copy of a rule, general examples, picks, when to deviate, scripts, claims | When a rule already there may go: Change a skill; how a rule is phrased: Word each rule | 520 | `only-what-claude-would-not-do-anyway` |
| Word each rule | Writes rules with a visible consequence and the exception in the same sentence. | The why, exceptions, form fitted to the failure, own lines, wrong/right pairs | Prose style: `write-markdown` | 280 | untested |
| Name it | Names a skill by verb, from a fixed set of prefixes. | The prefixes, the folder layout | Section headings: Structure the body | 130 | untested |
| Write the description | Names the moment a skill fires, in under 500 characters, alike in the start-up line. | The two drafts, the limits, the moment, the order of parts | Checking that it fires: `review-plugin`'s `references/behaviour-tests.md` | 510 | `trigger-write-skills` |
| Open consistently | Opens every skill with the same four parts, in fixed words where they matter. | Placement, failure modes, language pointer, caveat | The closing wording of a split: `references/split-by-language.md` | 250 | untested |
| Structure the body | Puts the main job first, and leaves no pointer dead after a move. | Headings, order, folding one-line points, cross-references | What goes in: Choose what goes in; what may be cut: Change a skill | 100 | untested |
| Split off a reference | Keeps a filler API listing out, and the principle in one place. | When a reference is earned and what it may hold | The fixed wording of a split: `references/split-by-language.md` | 130 | untested |
| `references/split-by-language.md` | Makes every language, dialect or topic split read alike. | Fixed wording, mirrored headings, order inside a reference | Whether to split: Split off a reference | 230 | untested |
