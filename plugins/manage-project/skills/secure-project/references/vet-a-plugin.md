# Vet a plugin

What to read before a plan names an outside Claude Code plugin, for `SKILL.md`'s Vet a plugin, which says why and when one is refused.
Say what each check found beside the proposal (code.claude.com/docs/en/plugins/security, read 2026-12-30).

- **Who publishes it.** `claude plugin marketplace list` prints each marketplace's source; the official names, such as `claude-plugins-official`, are accepted only from `github.com/anthropics/`, the community names pin nearly every entry to a commit, and every other marketplace is third-party, whatever its name suggests.
Anthropic's own install warning says it does not control or verify what a plugin includes, so a listing is not a review.
- **What it runs.** Clone its source at the version the listing names, read `hooks/hooks.json`, `.mcp.json`, any language-server configuration and every file in `bin/`, and run `claude --plugin-dir <clone> plugin details <name>`, which reads the files without starting a session, for its component inventory; a skill-only plugin runs nothing, while a hook, monitor or server runs on every session it is enabled in.
- **Where it sends data.** A server or hook that calls an outside service is an outside service in `SKILL.md`'s class table (Decide where each class may go), so a project holding private data names it in a signed-off decision or does without it.
- **Its licence and upkeep** — a licence that allows the use, and a source maintained recently enough to follow the tool it covers.
- **Its version, pinned.** Record the version or commit installed; auto-update is on by default for the official marketplaces and off for the rest, so a reviewed plugin can change on disk after it was vetted, and a review reads the installed version again (`claude plugin list`).
