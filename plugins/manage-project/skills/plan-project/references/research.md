# Look past these skills

For step 3 of `write-the-plan.md`'s Go from conversation to plan, where a language, framework or domain the project uses has no skill here: a language with no reference, a platform with its own tooling.
A session built from the general skills and memory alone re-decides what a maintained convention already settled.

1. **Take, in this order**, the language's official toolchain and style guide, then a language-server plugin, then a third-party skill or plugin.
   List what the known marketplaces offer with `claude plugin list --json --available`, filtered by name and description (Claude Code 2.1.330).
2. **Vet each candidate** as `secure-project`'s Vet a plugin says before naming it in the plan, since a plugin runs code.
3. **Propose it in the batch** as a decision with its case and the exact install command, and never run the command yourself, since it changes the user's configuration.
   With no user present, list it under Questions with the recommended answer "not installed; built without it", and build without it.
4. **Record which side wins as a decision**, so the build does not settle it file by file: where the outside plugin's advice and a house skill disagree, the house skill wins on what it covers and the outside one fills only what it leaves, unless the user names the outside one as the convention, as another method plugin leads where named.
5. **Record each one the project relies on** in `DEPENDENCIES.md` (`build-project`, Keep the records).
