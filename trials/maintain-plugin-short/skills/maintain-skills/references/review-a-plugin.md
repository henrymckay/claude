# Review a plugin

Every check to make when going over a skill, a plugin or a marketplace; skip one for something it does not have.
What each fault leads to is in `SKILL.md`: Settle a report for the user's own plugin, the findings alone for another's.

## Read the skills

- **Each description against its body, both ways**, and against the start-up text.
- **Each section against its row in the map**: it does that job, all of it and no other section's; on the user's own plugin a missing map is a fault.
- **Across skills**: duplicates and contradictions (grep each load-bearing rule's key words, and read side by side the skills that meet), dead pointers, and trigger overlap — write a handful of the user's typical prompts and say which descriptions claim each; two claiming one need a sharper boundary, none a wider description.
- **What has gone out of date**, in skills nobody edited too: re-run every command and code block, and check each version, price, limit and tool name against its source today, since a release or a vendor breaks one silently.
- **Rules overfitted to one project**, and general advice, which is listed and stays (`SKILL.md`, Change it and lose nothing).
- **Pointers between plugins**: a skill that names one in another plugin still reads correctly without it, and a toolchain's commands stay in the skill that owns the toolchain.
- **Real use**, where transcripts can be read: which skills loaded against those the work called for, and what the user had to correct.
- **A changed everyday model**: run each kept case three times without the plugin, and propose for removal the rule behind one that passes all three, within the limits `SKILL.md` sets; name each rule no case reaches as unchecked.

## Run the wiring

A hook, an agent or a link can read well and not work.

- **Every manifest validates**: `claude plugin validate --strict` on the marketplace and on each plugin, every plugin folder listed in `marketplace.json`, every skill in exactly one plugin.
- **Maps and pointers land**: `scripts/check_skill.py` (`SKILL.md`, Change it and lose nothing) on each plugin, which also prints each file's words and each description's length.
  Compare those, and each plugin's always-on cost (`claude plugin details <plugin>`), with the last review's, and look first at what grew while the rest held steady: each fix adds a sentence and nobody rewrites the whole.
- **Claude Code's own audits**, as leads to verify: `/doctor prompt-audit <folder>` for stale or conflicting instructions, and `/skill-doctor` for skills never used, whose description does not fire or which nobody needs.
- **Each hook runs**: pipe the start-up script a `SessionStart` and a `SubagentStart` input (`{"session_id":"x","hook_event_name":"SubagentStart","agent_id":"a"}`) and read what it prints, the second as valid JSON.
  Past 10,000 characters Claude Code hands over a file path instead.
  A prompt hook is checked by the message that should trip it.
- **The rules reach a subagent**, which loads `CLAUDE.md` but no session-start output: in an empty folder, run `claude -p` with `--setting-sources project,local` and a `--plugin-dir` for each plugin, so that nothing installed masks the result, and have a general-purpose subagent list the headings it sees.
  Each list and any shared text appear once in the session and once in the subagent, with one plugin and with all.
- **Shared text is one file**: where several plugins carry a copy, `cmp` the copies, and check any map of plugins to skills against the folders.
- **Each agent gets what its file names**: Claude Code ignores a field it does not know without an error, so after a change read the tools, skills, model and effort in one agent's transcript.
- **No agent or skill sets a model or an effort**: `grep -rn '^model:\|^effort:' plugins/*/agents plugins/*/skills/*/SKILL.md` prints nothing.
- **Each plugin changed since its last release has a higher `version`.**
- **Every symlink resolves**, no sync-conflict copy (`name 2.ext`) sits in the tree, and `.gitignore` covers editor folders, caches and OS files.
- **Reports can be filed**, where the plugin collects them: the `skill-feedback` label exists on its repository and `gh issue list` works there.

## Hold the other files against today's repository

- **The start-up lists match the skills both ways**, and an instruction file (`CLAUDE.md` or one that stands in for it) repeats nothing a plugin prints, unless it is the copy for a machine without the plugins, which then says the same.
- **The README, each instruction file, the plan and each start-up text, judged whole** for length and order as well as truth, never only the lines a fix touched: one patched time after time reads as drip-fed though every line is true.
  A section describing something the plan removes is a fault even while the thing still exists.
- **Each always-on file keeps to its word budget**, the plan's or one set now and recorded there, and holds nothing Claude does unasked, which every session would pay for.
- **The plan's decisions agree with the skills both ways**, and what it calls proven rests on a recorded, dated result: a skill's text, a unit test or a probe shows a design, not a result.
- **A scheduled task's prompt kept in the repository is still true**; one kept only in the task went stale unseen.
- **Memory restates no skill**: delete one that does, since memory stays on one machine, and move a correction the user keeps repeating into the skill it belongs to.
