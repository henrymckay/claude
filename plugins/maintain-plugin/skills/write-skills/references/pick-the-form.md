# Pick the form

What to build for a need, and how what goes beside a skill is written.
Each skill adds a trigger to miss and a description to a budget every plugin shares, so it has to earn its place.

1. **Write the need down as what went wrong or what is wanted, from a source you can point at**: the user's request, a failure in a real session, a correction they made, or a trusted document such as the tool's own docs or a standard.
   A need with no source waits for one, since a rule invented to be thorough takes the attention the real ones need.
2. **Look for what already covers it**, be it a built-in command or setting, an installed plugin or a section of an existing skill, and use or extend that first.
   Before adding security machinery to a plugin, ask whether the vendor's own control covers it, and set that up instead: three sweeps of a home-made guard drew a finding each round, and it stopped 531 of 2,841 ordinary calls to catch 26 worth asking about, until it was removed.
3. **Pick the lightest thing that meets it** (code.claude.com/docs/en/features-overview compares them):
   - **nothing**, where Claude does it unasked or the need will not come back;
   - **a line in `CLAUDE.md`** for a fact or rule wanted in every session;
   - **a hook, a permission rule or a setting** for what must happen or be refused every time, since a skill can only ask;
   - **a script** for a mechanical step that runs keep rewriting, since each rewrite is a fresh chance to get it wrong;
   - **a skill**, or a section of one, for knowledge, a method or a standing instruction wanted at certain moments: in the plugin whose job it is, else in the project's `.claude/skills/` where only that project needs it, or the user's `~/.claude/skills/`;
   - **a reference** for what a skill cannot hold;
   - **a subagent** where a job needs a reader who has not seen the work, tools withheld or the same brief every time; anything else the session does itself, since a hand-over loses detail both ways;
   - **a connector** to reach an outside service.
4. **Say which you chose and what you turned down**, above all where the user named another form.

Anthropic's own tools show how most are built: `skill-creator` drafts a skill, and `plugin-dev` covers a hook, an agent, a command or an MCP server, its `plugin-validator` and `skill-reviewer` agents giving a second opinion.
Read a command's `--help` rather than recall its flags, and propose a missing tool to the user, who installs it, doing its part by hand meanwhile.

## Write a reference or a script

- **A reference holds mechanics too long for the skill, a rare case or a worked trap**, and the skill says at the step that needs it when to read it.
  It lists no API, since a list of one buries the real traps in filler.
- **A script goes in the skill's `scripts/`**, its test beside it, and the step that needs it gives the command.

## Write an agent

- **Lean on a skill for the method**, preloaded by `skills`, and say only what the agent is given, what it must not see and what it returns.
- **Tell it from every other agent** by its name and description: two that differ only by the occasion are one.
- **Withhold tools by `disallowedTools`**: editing tools from a judge, and `mcp__*` with whatever else acts outside from a role that should not act there; never by a `tools` list, which shuts out each tool that ships later.
- **Name no model or effort**, here or in a skill's frontmatter: it holds the work to that level after a better one ships.
