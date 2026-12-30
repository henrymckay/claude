# Map of secure-project

Decides where data and credentials may go; loads before code that reads private data or others' content, holds a credential or serves something. Limit: 3,300 words, down from 4,021; what a slip cannot take back comes first.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before the first risky line of code | Triggers | Rules: the body | 95 | `trigger-secure-project` |
| Secure the project | Keeps an existing project's security policy where it is stricter, and never loosens this one | Neighbouring skills, common mistakes | The style rule, which safety is not part of: `plan-project`, Pick up an existing project | 190 | untested |
| Hold these in every session | Has a person confirm each step that cannot be taken back, and treats a refusal as final | Steps a person always confirms; what a refusal ends | The controls that enforce some of them: Use Claude Code's own controls | 205 | untested |
| Classify the data | Labels every input and output, treating unlabelled ones as private | The four classes; who may loosen one | Where a class may go: the next section | 200 | untested |
| Decide where each class may go | Checks each destination against a table first | The table, and how to read it | Picking a host or store: `deploy-project`, `store-data` | 400 | untested |
| Keep secrets out | Scans each commit for secrets; replaces a leaked one before deleting it | Storing and scanning | Rewriting history: `use-git`, Push. Listing secrets: `build-project`, Keep the records | 270 | untested |
| Hold a credential for an account with money in it | Uses read-only keys, and leaves each payment to a person | Extra rules for money accounts | Ordinary secrets: Keep secrets out | 430 | untested |
| Treat what the project reads as data | Reports instructions found in inputs, and strips spreadsheet formulas | Untrusted input | What an unwatched run is refused: `build-project`, `references/unattended.md` | 370 | untested |
| Guard what is served | Nothing shown: plain Claude locked the page too | Access to pages and APIs | Picking a host: `deploy-project` | 270 | `security-check-before-balances-go-on-the-wifi` |
| Vet a plugin | Reads a plugin's source before proposing it | Why, and when to refuse | The five checks: `references/vet-a-plugin.md`. Finding and proposing one: `plan-project`, Go from conversation to plan | 150 | untested |
| Use Claude Code's own controls | Sets permissions and the sandbox instead of trusting wording | Four facts to hold before the reference is read | What each control does and leaves open, and the template: `references/controls.md`. An unwatched run's set-up: `build-project`, `references/unattended.md` | 175 | untested |
| Review it | Nothing shown: its independent check did not run | Dependency audit, security review, history scan | When a gate runs them: `build-project`, Gate it | 270 | `security-check-before-balances-go-on-the-wifi` |
| `references/vet-a-plugin.md` | Checks who publishes a plugin, what it runs and where it sends data | The five checks | When one is refused: Vet a plugin | 280 | untested |
| `references/controls.md` | Knows what each mode, rule and sandbox setting stops and what it does not | Modes, rules, the sandbox and what it hides by default, managed settings, the template and its gaps | Steps a person always confirms: Hold these in every session | 800 | untested |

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
