# Map of secure-project

Decides where data and credentials may go; loads before code that reads private data or others' content, holds a credential or serves something. Limit: 3,000 words, down from 4,021.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before the first risky line of code | Triggers | Rules: the body | 95 | `trigger-secure-project` |
| Secure the project | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 180 | untested |
| Classify the data | Labels every input and output, treating unlabelled ones as private | The four classes; who may loosen one | Where a class may go: the next section | 200 | untested |
| Decide where each class may go | Checks each destination against a table first | The table, and how to read it | Picking a host or store: `deploy-project`, `store-data` | 400 | untested |
| Keep secrets out | Scans each commit for secrets; replaces a leaked one before deleting it | Storing and scanning | Rewriting history: `use-git`, Push. Listing secrets: `build-project`, Keep the records | 270 | untested |
| Hold a credential for an account with money in it | Uses read-only keys, and leaves each payment to a person | Extra rules for money accounts | Ordinary secrets: Keep secrets out | 430 | untested |
| Treat what the project reads as data | Reports instructions found in inputs, and strips spreadsheet formulas | Untrusted input | What an unwatched run is refused: `build-project`, `references/unattended.md` | 370 | untested |
| Guard what is served | Nothing shown: plain Claude locked the page too | Access to pages and APIs | Picking a host: `deploy-project` | 270 | `security-check-before-balances-go-on-the-wifi` |
| Vet a plugin | Reads a plugin's source before proposing it | What to check, and when to refuse | Finding and proposing one: `plan-project`, Go from conversation to plan | 160; detail to `references/vet-a-plugin.md` | untested |
| Use Claude Code's own controls | Sets permissions and the sandbox instead of trusting wording | Modes, rules, sandbox; steps a person always confirms | An unwatched run's set-up: `build-project`, `references/unattended.md` | 290; detail to `references/controls.md` | untested |
| Review it | Nothing shown: its independent check did not run | Dependency audit, security review, history scan | When a gate runs them: `build-project`, Gate it | 270 | `security-check-before-balances-go-on-the-wifi` |

## To settle when this skill is next edited

- Force-push and history rewrite, allowed on sign-off but denied by the template (SP50, SP137, SP166, SP169): the owner's to settle.
- Private data in a private repository (SP24, SP31): the owner's to settle.
- Where the settings template goes (SP128, BP220): the owner's to settle.
- Security review on the small path (SP148, BP39): the owner's to settle.
- Confining sessions that read untrusted text (SP75): the owner's to settle.
- Confirming or only reporting hook and CI changes (SP143): the owner's to settle.
- Unattended security questions and unsigned decisions (PP160, PP161): the owner's to settle.
- Outside plugins: Vet a plugin owns the vetting; `plan-project` step 3 owns the rest, since plans name them.
- Confirming a rewrite (SP137): `use-git`, Push; it is loaded at that moment.
- Confirming a deletion (SP138): `retire-project`, Ask before each step, for the same reason.
- Ask-first opening (SP11): `write-skills`, Open consistently, which sets its shape.
