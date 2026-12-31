# Map of write-markdown

Sets how Markdown is written for people and for models; loads before the first line of any Markdown. Limit: 1,700 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before any Markdown is written | Triggers | — | 80 | `trigger-write-markdown` |
| Write Markdown | Settles who the reader is before writing; matches an existing project's style when adding to it | The two readers, common mistakes | Style rule: `plan-project` | 155 | untested |
| Universal principles | Nothing shown: a heading with no text | Only what serves both readers, in the four sections below | One reader only: For humans, For LLMs | 10 | untested |
| Words | Uses British spelling, and matches neighbouring sections' length; meant to correct a dead command in the file, which it only reported before | Truth of what is kept and how much to check, wording, density, instructions | A plan's wording: `plan-project`'s `references/skeleton.md`, Write it for Claude | 300 | `shorten-without-losing-an-exception` |
| Structure | Gives each section something no other has; writes short sentence-case headings; prefers lists to tables | One job per section, headings, lists, tables | A skill's sections: `write-skills`, Give each job one home | 210 | untested |
| Formatting | Puts each sentence on its own line | Line breaks, bold, code names | Emoji and full stops: For humans | 175 | untested |
| Code blocks | Leaves comments and alignment out of commands | Commands and examples | Code style: `write-python` | 100 | untested |
| For humans | Adds emoji anchors, full stops and links; drops the Oxford comma | House style, links, callouts, accessibility | Docstrings: `write-python`, Docstrings | 310 | untested |
| For LLMs | Cuts default advice from a `CLAUDE.md`, as plain Claude also did; gives the aim before any steps and puts what matters most first | `CLAUDE.md`, prompts, always-on files, word budgets, judging a file whole, aim before steps, order | Skill descriptions: `write-skills`'s `references/make-it-load.md`. Plan length: `plan-project`, Keep it current. When a review checks a file: `review-project`, `review-plugin` | 395 | `shorten-without-losing-an-exception` |
