# Coverage map

What has been proven so far, and by which run, against the requirements in [`PLAN.md`](PLAN.md).

Rows are a project's stages (R6); each cell names what delivers it and its grade.
**S** seen once, **R** repeated on a second kind of project, **F** failing at its last recorded result, **D** designed only, **G** a gap and its issue, **—** not wanted yet (note below).
Runs: **T1** nightly pipeline (M4, 2026-11-10); **T2** dashboard over its store (M18, 2026-11-12); **T3** three evaluated dashboard builds (2026-11-12); **T4** public scheduled pipeline with alerts, acceptance run 2026-11-19 at `ab59d13`; **T5** each plugin alone (2026-11-11, 2026-11-21); **T10**, **T11** throwaway cloud sessions in the owner's public sandbox repository, T11 with the shipped hook.
T1 and T2 predate the records, so their grades rest on the dated milestone notes until their next run.

| Stage | R1 | R2 | R3 | R4 | R5 | R7 | R8 | R9 |
|---|---|---|---|---|---|---|---|---|
| Frame | S autonomous plan T2 | R frame wider T1 T2; D outside plugins | R classes T1 T4 | S alone T5 | R sources T1 T2 | S Opus plan T2 | R docs read T1 T2 | D |
| Plan | S unsigned T2 | S best in class T3; G top model for plans 168 | S classes T4; D threat model | S alone T5 | R Verification lines T1 T2 | D budget line | S kept current T4 | D size rule |
| Design | D | S design system T3; G medium's conventions 159 | D loopback guard | S alone T5 | D grain, key | D run cost | S pick changed (D69) | — (1) |
| Build | D pinned plugins loaded, branch back T11, a probe; D finish by the owner's diff | S evaluator T3 | D cloud VM refused an off-list host T10, another repository's API refused, git push untested; D binding branch rule; D permission rules | S alone T5; G subset 152; G mid-task triggers 187, after compaction 195 | S coverage T4; G figures 153 | S Sonnet, `costs.py` T2 | R feedback mid-build T1 T4 | D |
| Verify | S review T2; G 181 | S cold read T3 | S secret check, sweeps (T4's R8 not run) | S alone T5 | F Acceptance and R1, R2, R4 failed, five not run T4; G debugging 148 | S `costs.py` T4 | D pick challenged | D |
| Deploy | D deploy after the owner's merge; G from afar 155 | F dashboard slick and fast T4 (R4) | S deployed at no cost T4 (R6) | S alone T5 | F scheduled slot did not fire T4 (R2) | S free tier T4 (R6); D bill read | S tiers re-checked | — (1) |
| Operate | F nightly fetch with no machine on T4 (R1, R2); G after failure 151 | D stale alert (T4's R12 not run) | D rotation; G 151 | S alone T5 | D stale threshold (D86) | D usage read | G update cadence 151 | — (1) |
| Undo | G 156 | — (2) | D a person confirms each delete; G 156 | G 156 | G 156 | — (2) | — (2) | — (2) |
| Retire | — (3) | — (3) | D revoke first | D alone | D removal confirmed | D billing stopped first | — (3) | — (3) |
| Improve the plugins | S weekly sweep | D outside skills | R no connectors, no project data, sweeps | S shared rules T5; G versions 152 | S records (sweep 13); G control 150 | S budgets per sweep | S issues closed by run; G improvement 150; G review proposals 191, cold read 201 | D; G output styles 160 |

1. No decision for the owner arises here beyond the plan's.
2. Earned once a project can be rolled back or restored (issue 156).
3. Every teardown step is outward and confirmed one by one (D80).

Issue 71, trading, waits for its first project (Not yet).

## Kinds of project built so far

| Kind | Status | Evidence |
|---|---|---|
| Nightly Python pipeline over licensed data, local store | built and reviewed, local | T1 |
| Dashboard over that store, FastAPI and React | built and reviewed, local | T2, T3 |
| Public scheduled pipeline with alerts | deployed; acceptance failed R1, R2, R4 and Acceptance | T4 |
| Static dashboard; private data over Tailscale; a read-only real account | not yet | M21, M22, M20 |
| TypeScript front end or Worker; intraday; an uncovered language | designed | D97, D87, D90, D105 |
