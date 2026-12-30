# Check the wiring

What ties the skills to a session, checked by running it.
Anthropic's `plugin-dev` plugin, if installed, checks hooks, manifests, agents and commands more deeply; without it, `claude plugin validate --strict` and running each hook are the floor.

- **Every manifest validates**: `claude plugin validate --strict` on the marketplace and on each plugin, which fails on warnings the runtime tolerates (a missing author, an unknown field), with every plugin folder listed in `marketplace.json` and every skill in exactly one plugin.
- **The built-in audits, read as leads**: `/doctor prompt-audit <plugin folder>`, in a session, for outdated or conflicting instructions across skills and instruction files, and, on a machine that has used the plugins, `/skill-doctor` (`claude -p "/skill-doctor"` prints it), whose never-invoked skills are a description that does not fire or a skill nobody needs.
Verify each finding against the files before acting, as for the cold read.
- **Each hook runs**: pipe the session-start script a `SessionStart` and a `SubagentStart` input (`{"session_id":"x","hook_event_name":"SubagentStart","agent_id":"a"}`) and read what it prints, the second as valid JSON whose `additionalContext` stays under the 10,000 characters past which Claude Code hands over a file path instead; a prompt hook is checked by the case that should trip it.
- **The rules reach a subagent**, since a subagent loads `CLAUDE.md` but no session-start output, and every judge and handed-over job runs in one: in an empty folder, run `claude -p` with only the plugins (`--setting-sources project,local` and a `--plugin-dir` each, so neither the user's `CLAUDE.md` nor an installed copy masks the result) and have it spawn a general-purpose subagent in the foreground that lists the headings it can see.
Confirm each count in both transcripts' hook records: every plugin's list and the shared rules once in the session and once in the subagent, with one plugin and with all.
- **Each preset agent gets what its file names**: a field name Claude Code does not know is ignored without an error, so read the tools and skills in one agent's transcript after a change to its frontmatter.
- **No agent file or skill sets a model or an effort** (`grep -rn '^model:\|^effort:' plugins/*/agents plugins/*/skills/*/SKILL.md` prints nothing), since one that does holds its role to that level after a better one ships (`write-skills`, Keep it to size).
- **Each plugin whose files changed since its last release has a higher `version`**, in `plugin.json` and any marketplace entry that states one, since an installed copy updates only when that string moves (`SKILL.md`, Undo a bad update); `claude plugin tag <plugin folder> --dry-run` reports whether the two agree.
- **The shared rules are one file.** Where every plugin of a marketplace carries the same rules, such as a map of each plugin to its skills so a plugin installed alone can name what it lacks, they sit in one file copied byte for byte into each plugin and printed once however many are installed: `cmp` the copies, and check the map against the plugin folders and the symlink wiring's instruction file.
- **Each instruction file holds what its wiring needs and no more**: one for a machine with the plugins installed carries only the owner's own rules, since anything the plugins print it would add a second copy of; one for the symlink wiring carries the owner's rules and everything the plugins print, and the two agree on the owner's rules.
- **Every symlink resolves**, into `~/.claude` and from a top-level `skills/` folder into the plugins, or is dangling on purpose.
- **`.gitignore` covers what should never be committed**: editor folders, caches, OS files, folders synced in by other tools.
- **No sync-conflict copies** (`name 2.ext` from iCloud and the like) sit in the tree.
- **Each trigger suite passes**, run from every plugin folder the sweep touched (`references/behaviour-tests.md`, Run the trigger suites).
- **The feedback wiring works**: the `skill-feedback` label exists on the plugin's repository and `gh issue list` runs authenticated (`gh api` where GraphQL is blocked).
