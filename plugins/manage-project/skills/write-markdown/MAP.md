# Map of write-markdown

Sets how Markdown is written for people and for models; loads before the first line of any Markdown. Limit: 1,600 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before any Markdown is written | Triggers | Rules: the body | 80 | `trigger-write-markdown` |
| Write Markdown | Settles who the reader is before writing | The two readers, common mistakes | Ask-first shape: `write-skills`, Open consistently | 150 | untested |
| Universal principles | Nothing shown: a heading with no text | Only what serves both readers, in the four sections below | One reader only: For humans, For LLMs | 0 | untested |
| Words | Uses British spelling, and matches the length of neighbouring sections | Wording, density, instructions | A plan's wording: `plan-project`, Write it for Claude | 235 | `shorten-without-losing-an-exception` |
| Structure | Writes short sentence-case headings; prefers lists to tables | Headings, lists, tables | A skill's sections: `write-skills`, Structure the body | 175 | untested |
| Formatting | Puts each sentence on its own line | Line breaks, bold, code names | Emoji and full stops: For humans | 175 | untested |
| Code blocks | Leaves comments and alignment out of commands | Commands and examples | Code style: `write-python` | 90 | untested |
| For humans | Adds emoji anchors, full stops and links; drops the Oxford comma | House style, links, callouts, accessibility | Docstrings: `write-python`, Docstrings | 310 | untested |
| For LLMs | Did worse than plain Claude: it reported a dead command but left it in the file | `CLAUDE.md`, prompts, always-on files, word budgets | Skill descriptions: `write-skills`, Write the description. Plan length: `plan-project`, Keep it current | 320 | `shorten-without-losing-an-exception` |

## To settle when this skill is next edited

- Docstrings that carry the why (WM57): `write-python`, which loads whenever a docstring is written; drop the line here.
- Cutting what Claude does anyway (WS60, RP128): For LLMs owns it, since `write-skills` builds on this skill.
- Whole-file judgement and word budgets (RP148, RP150, RV61): For LLMs owns them; the reviews say only when to check.
- Ask-first opening (WM13): `write-skills`, Open consistently, which sets its shape.
