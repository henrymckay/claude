# Pick the form

What to build for a need, and how a plugin, a reference, a script and an agent are made.
Each skill adds a trigger to miss and a description to a budget every plugin shares, so it has to earn its place.

1. **Write the need down as what went wrong or what is wanted, from a source you can point at**: the user's request, a failure in a real session, a correction they made, or a trusted document such as the tool's own docs or a standard.
   A need with no source waits for one, since a rule invented to be thorough takes the attention the real ones need.
   For a whole subject, as in "make me a plugin for X", ask the user once, all together and with recommended answers, for what only they know: their picks, numbers and exceptions.
   Without these the skill ends up empty, since Claude does the general part well alone.
2. **Look for what already covers it**, be it a built-in command or setting, an installed plugin or a section of an existing skill, and use or extend that first.
   Before adding security machinery to a plugin, ask whether the vendor's own control covers it, and set that up instead: three sweeps of a home-made guard drew a finding each round, and it stopped 531 of 2,841 ordinary calls to catch 26 worth asking about, until it was removed.
3. **Pick the lightest thing that meets it** (code.claude.com/docs/en/features-overview compares them):
   - **nothing**, where Claude does it unasked or the need will not come back;
   - **a line in `CLAUDE.md`** for a fact or rule wanted in every session;
   - **a hook, a permission rule or a setting** for what must happen or be refused every time, since a skill can only ask;
   - **a script** for a mechanical step that runs keep rewriting, since each rewrite is a fresh chance to get it wrong;
   - **a skill**, or a section of one, for knowledge, a method or a standing instruction wanted at certain moments: in the plugin whose job it is, else in the project's `.claude/skills/` where only that project needs it, or the user's `~/.claude/skills/`;
   - **a plugin of its own** where the job is no plugin's yet, and several projects or other people want it and would install, update or switch it off without the rest; one skill can be enough, and a number of them is no reason by itself;
   - **a reference** for what a skill cannot hold;
   - **a subagent** where a job needs a reader who has not seen the work, tools withheld or the same brief every time; anything else the session does itself, since a hand-over loses detail both ways;
   - **a connector** to reach an outside service.
4. **Say which you chose and what you turned down**, above all where the user named another form.
   Where they asked for a plugin in so many words, build one and name any lighter choice, never swap it in.

Anthropic's own tools show how most are built (`SKILL.md`, Use Anthropic's tools first); read a command's `--help` rather than recall its flags.

## Start a plugin

- **Put it at `plugins/<plugin>/` in the repository that covers its area**, even as the first there, so that another can join it; start a repository only where none covers it, or where different people should see it: a local `git init` is yours to do, a hosted repository the user's.
- **Give it what it cannot do without**, named in the user's own library by `references/house-forms.md`:
  - `.claude-plugin/plugin.json`, alone in that folder, with `name`, `description`, `version` and `author`, or `claude plugin validate --strict` fails it, as it does a `name` that starts with `claude-` or `anthropic-` (2.1.358, 2026-12);
  - the part it is for, mostly one skill with its map (`references/draw-the-map.md`), and that skill's first cases in `evals/`;
  - an entry of the same name in the repository's `.claude-plugin/marketplace.json`, or nobody can install it;
  - a `README.md` for the repository, saying what each plugin is for and how to install it, and a licence before others use it.
- **Add any other folder when step 3 earns what goes in it**: `agents/`, `hooks/`, an `.mcp.json`, a skill's `references/`, `scripts/` and `assets/`; never `commands/`, the older form of a skill (Claude Code docs, 2026-12).
- **`claude plugin init <plugin> --with skills` scaffolds one, but in `~/.claude/skills/`**, where each new session loads it half made (2.1.358, 2026-12): move it to its repository, replace `skills/example/`, whose placeholder description strict validation passes, delete the extra `SKILL.md` at its root with the manifest's `skills` line, and take out the user's email, which it copies from `git`.
- **Try it with `claude --plugin-dir <plugin folder>`**, which installs nothing.

## Write a reference or a script

- **A reference holds mechanics too long for the skill, a rare case or a worked trap**, and the skill says at the step that needs it when to read it; one that answers a request of its own is a second skill.
  It lists no API, since a list of one buries the real traps in filler.
- **A script goes in the skill's `scripts/`**, its test beside it, and the step that needs it gives the command.

## Write an agent

- **Lean on a skill for the method**, preloaded by `skills`, and say only what the agent is given, what it must not see and what it returns.
- **Tell it from every other agent** by its name and description: two that differ only by the occasion are one.
- **Withhold tools by `disallowedTools`**: editing tools from a judge, and `mcp__*` with whatever else acts outside from a role that should not act there; never by a `tools` list, which shuts out each tool that ships later.
- **Name no model or effort**, here or in a skill's frontmatter: it holds the work to that level after a better one ships.
