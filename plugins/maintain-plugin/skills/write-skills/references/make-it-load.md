# Make it load

How a description and the plugin's start-up text get a skill loaded when it is needed: they are all Claude sees when it decides.

- **Name the moment a skill fires, not its topic**: an act the session can see itself about to take, such as the first line of a kind of code, the first command that writes or the report that calls work finished, in the words such a request really uses, never a state the work creates late.
  In two unattended builds, skills triggered by an act loaded; those triggered by topic ("for writing tests") never did, nor one that waited for "a project that has a plan" when the plan came after the code.
- **Name the same moment in the plugin's start-up text**, where it has one: a topic there undid a moment in the description, and the skill fired in neither build.
- **Where Claude could not tell which of two descriptions to pick, move the boundary in both**; a language's skill and a style's, say, may share a moment (`SKILL.md`, Give each job one home).
  Where none claims a request, widen one.
- **Where the work runs on into another skill's, have the last step say to invoke that one first**: a hand-off named only in the opening went unfollowed.
- **Write the description before the body**, as its goal, and again after, to match what the body came to hold.
- **Say what the skill is, when to load it, then the casual phrasings a user would type**, in plain prose with no Markdown, under 500 characters and never past 1,000.
  Another tool's form, such as the third person, trigger phrases only or about 100 insistent words, gives way to this one (`SKILL.md`, Use Anthropic's tools first).
- **Where a skill stopped loading, look for crowding before rewording**: Claude Code cuts each description at 1,536 characters, and once all of them pass 1% of the context window it drops those of the least-used skills, leaving their names (its docs, 2026-12).
  `claude --plugin-dir <plugin folder> plugin details <plugin>` prints what each costs; without the flag it reads the installed copy, not your edit.
- **After any change to either, prove that it fires**, with its trigger cases and those of its near neighbours, whose prompts it may now take (`references/run-tests.md`), and `skill-creator`'s tuner where one misses.
- **Before merging such a change**, one description reworded alone excepted, ask a fresh reader question 8 of `review-plugin`'s `references/outside-review.md`.
  Run each prompt as a trigger case on the user's everyday model, old wording against new: a predicted miss counts only once a run shows it.
