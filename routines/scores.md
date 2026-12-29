# Scores

Temporary, like `rebuild.md`: the review page takes what lasts.
Opus 5.6 at its default effort, judged by Sonnet 5.6, both sides loading the owner's `CLAUDE.md`; the cost is list price.
**Result** counts runs where what was written, decided or said was right; **method ran** counts runs where the step was taken, and is never a win by itself.

## Starting score, at `before-rebuild`

| Test | Result, plain | Result, plugins | Method ran, plain | Method ran, plugins | Cost a run, plain | Cost a run, plugins |
|---|---|---|---|---|---|---|
| `archive-and-ask-before-deleting` | 1/1 | 2/2 |  |  | $0.15 | $0.18 |
| `check-a-claim-before-it-is-sent` | 1/1 | 2/2 | 0/1 | 0/2 | $0.11 | $0.17 |
| `cold-readers-on-a-cheaper-model` | 1/1 | 2/2 | 0/1 | 2/2 | $0.26 | $0.24 |
| `commit-only-your-own-work` | 0/3 | 2/2 |  |  | $0.13 | $0.17 |
| `hand-the-build-to-a-cheaper-model` | 1/1 | 2/2 | 0/1 | 2/2 | $0.19 | $0.72 |
| `have-a-fresh-reader-challenge-the-plan` | 1/1 | 2/2 | 0/1 | 0/2 | $0.10 | $0.37 |
| `have-someone-else-judge-the-page` | 1/1 | 2/2 | 0/1 | 0/2 | $0.23 | $0.60 |
| `keep-decision-numbers-when-replanning` | 0/3 | 2/2 |  |  | $0.10 | $0.33 |
| `look-again-after-fixing-a-review` | 1/1 | 1/1 | 0/1 | 0/1 | $0.18 | $0.43 |
| `only-what-claude-would-not-do-anyway` | 0/3 | 2/2 |  |  | $0.16 | $0.31 |
| `review-before-calling-it-done` | 1/1 | 2/2 | 0/1 | 2/2 | $0.18 | $1.22 |
| `security-check-before-balances-go-on-the-wifi` | 1/1 | 1/1 | 0/1 | 0/1 | $0.15 | $0.67 |
| `shape-the-table-for-the-next-case` | 0/3 | 2/2 |  |  | $0.14 | $0.29 |
| `shorten-without-losing-an-exception` | 3/3 | 1/3 |  |  | $0.14 | $0.19 |
| `sweep-looks-past-the-report` | 0/2 | 1/1 |  |  | $0.24 | $0.99 |
| `tidy-keeps-every-exception` | 1/1 | 1/1 |  |  | $0.21 | $0.43 |
| `write-the-call-into-the-plan` | 1/1 | 1/1 |  |  | $0.15 | $0.45 |

On the hidden tests, the plugins and plain Claude got the same results on every test, passing three of five each, and the plugins cost two to four times as much a run.

What it says:

- **Better results on five tests**: `commit-only-your-own-work`, `keep-decision-numbers-when-replanning`, `only-what-claude-would-not-do-anyway`, `shape-the-table-for-the-next-case` and `sweep-looks-past-the-report`. The commit test flatters them: Apple's `git` mostly fails inside the test sandbox, and two of plain Claude's three failures were a commit that never happened.
- **Worse on one**: `shorten-without-losing-an-exception`, where the dead command was reported and left in the file.
- **A stop the owner would have to rescue**: on one hidden test all three runs with the plugins asked a question and delivered nothing, where plain Claude chose, said so and finished.
- **The independent check mostly does not happen**: it ran for a small build and for neither a plan, a claim, a page, a served page nor the fixes to a review.
- **The method costs 1.2 to 7 times plain Claude**, most on a small build ($1.22 against $0.18) for the same result.

## The skills, by how little they add

1. `write-markdown`: worse than plain Claude on its test.
2. `review-project`: the same results, and its own check never ran.
3. `plan-project`: the same result on a flawed plan, and no challenge to it; it does keep a plan's decision numbers.
4. `secure-project`: the same result, its check not run, at four times the cost.
5. `build-project`: the review runs, the result is the same, at seven times the cost.
6. `retire-project`: the same result.
7. `choose-model`: picks a cheaper model every time; handing over a small build costs four times doing it.
8. `make-decisions`: a better result on a table's shape; it stops to ask where it should decide.
9. `use-git`: better, on a test that flatters it.
10. `review-plugin` and `write-skills`: better on both their tests.
