# Evaluate the running surface

How `SKILL.md`'s Evaluate the running surface is done: the brief the `evaluator` agent gets, and how it takes screenshots, measures and judges.
The criteria, what it returns and what it may not do are in `agents/evaluator.md`.

## Brief the evaluator

The session that ran the milestone's gate starts it, new each round, and waits for its report (`choose-model`, Hand work over).
Give it only what a stranger opening the product would have, never the builder's account, since an evaluator told what to expect tends to find it:

- **What it is and where it is used**, in one line from the plan's Goal or, with no plan, the user's request, and the screen list or interface from the plan's Interface.
- **How to reach it** — the launch command and its port, the file to open, or the command to run — where the screenshots go (`evaluation/round-<n>/` in the project, git-ignored), and this skill's `scripts/shoot.py`, by its full path.

## Report the rounds

Each round's report gives the criteria passed and failed, what the builder changed, and, where there is a plan, the round's cost from its own row in `costs.csv`; a page with no plan keeps none.
After the last round `SKILL.md` allows, what still fails goes under the plan's Questions, or in the reply, with the evaluator's evidence and proposed change, and the milestone is ticked unless the failure breaks a requirement.

## Screenshot a screen

`scripts/shoot.py`, run with `uv run --script <its path> <url> <out>` on any Python from 3.12, takes every screen at desktop and phone width in both schemes, driven by the page's `data-view` and `data-ready` signals (`write-entry-points`, Dashboard), and reports any page error and any sideways scroll:

- **For a page with no `data-ready`**, such as a single file opened by hand, set `READY=html` and pass its `file://` address, or the script waits 30 seconds for the signal and fails.
- **The scheme comes from the browser's `color_scheme`**, which the page follows by default (`design-interface`, Light and dark), so the script never clicks the toggle.
- **The sideways-scroll check compares `scrollWidth` with the window's width**, since a full-page screenshot hides a page wider than 390 px.

## Measure what a screenshot cannot

- **Speed** — time a control with `performance.now()` from the click until `data-ready` returns to `1`, five times on the real data, and report the median; on a busy machine, re-run a miss before failing it.
- **Focus** — press Tab through the first screen and screenshot each stop, which shows a focus ring or its absence.
- **Contrast** — the tokens pass by construction, so check only a colour the build added, against the surface it sits on.
- **States** — force each where the evaluator can: point the app at an empty or missing file in a scratch copy of the store, or wait out the staleness threshold with a stubbed clock where the app has one.

## Run a headless browser without touching the system

- **Install Playwright's headless shell into the project**, with `PLAYWRIGHT_BROWSERS_PATH` set to a git-ignored `.browsers/` folder and `uv run --with playwright python -m playwright install --only-shell chromium`, so nothing lands in the user's caches and nothing updates itself later.
- **Where Playwright has no build for the system** (Playwright 1.65 has none for macOS 13), set `CHROME` to the installed Chrome's binary (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` on a Mac): Playwright launches it headless with a throwaway profile, `--disable-component-update` stops it fetching components, and the application itself is only read, never written.
- **Never install a browser at user or system scope**, and never through a package manager that updates it in place.

## Judge a command or an API

A command-line tool is judged from a session the evaluator runs in a scratch folder against a small real store: `--help` at the root and for each command, the everyday invocation in each output form, on a terminal and piped, two wrong invocations (a bad option, a missing input), and the exit code of each.
An API is judged from its docs page, screenshotted as above, and from a request to each route with good and bad parameters, and a range past its page limit.
A message is judged from the preview of each kind, run against a fixed case, never from a real send, which is an outward action.
A README is judged from a fresh clone in a scratch folder, its quick start run as written.
The session's transcript is the evidence, saved beside the screenshots.
