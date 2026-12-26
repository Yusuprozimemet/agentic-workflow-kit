# Agentic workflow kit

A spec-first way to change a codebase with coding agents, one day spec at a time, and a dashboard
that measures it. It holds the agent briefs (`.claude/agents/`), the spec rules
(`specs/README.md`), the pull request template and CI (`.github/`), the dashboard
(`dashboard/build/spec-drift.py`, `dashboard/page/`), and the tools and their tests (`tooling/`,
`dashboard/tests/`).
[CLAUDE.md](CLAUDE.md) gives five principles and the working order,
[docs/procedure.md](docs/procedure.md) the detail of each step, and [plan.md](plan.md) the goal.
[docs/workflow.md](docs/workflow.md) draws the work,
[docs/architecture.md](docs/architecture.md) the parts underneath (agents, scripts, CI, a day's PRs,
a criterion's life, the close and the dashboard), and [docs/end-to-end.md](docs/end-to-end.md) both
as one system, from a line of the plan to the page.

## What it does

The kit is a working order and the checks that hold an agent to it, not a generator. A spec
says what a day must make true; the kit's question is whether each claim of "done" can be shown.

- **A plan and day specs.** `plan.md` holds the goal in phases; each day is
  `specs/day-NN-<slug>.md`, with criteria that keep their ID (`C12.3`) and wording outside a
  spec-change PR (CI: "Criteria keep their wording").
- **Every criterion is `new` or `hold`, and every check has been seen to fail.** A `new` check
  fails on the code before the day (`tooling/breaks/seen-red.py`, `tooling/breaks/track-red.py`); a `hold`
  check is broken on purpose once (`tooling/breaks/break.py`), and the PR records what it reported.
- **Evidence replayed after the close.** The closing PR ticks each criterion with its test and
  PR and commits a break manifest; after the merge, `evidence.yml` re-runs the Verify commands and
  the recorded breaks at their commits (`tooling/close/evidence.py`). The next session checks the run
  before starting the next day and stops for a failed, stale or missing replay; CI cannot block
  the merge it replays.
- **Separate agents with fresh contexts.** A plan-auditor and a spec-auditor read the specs
  against the code before any work, a track-reviewer reads each brief and each diff, an implementer
  writes the code from the brief, a defect-rater relabels a phase's defects blind at its last close
  (`tooling/close/relabel.py`), and three end-of-phase auditors judge the whole. An instrument-auditor
  recounts the dashboard, only when asked. Auditors only read: a hook blocks their writing git and `gh`
  commands (`tooling/guards/auditor-guard.py`), but reads commands rather than what programs do and is
  not a sandbox. The main session reviews, breaks, commits and writes the
  PR; the maintainer merges.
- **Small PRs in order.** One PR per track, from fresh `main`, under 400 changed lines; names,
  the template and frozen files checked in CI (`.github/workflows/pr-checks.yml`).
- **A measured record.** Every defect is one `Defect` line (`found:`, `cause:`, `made:`); every
  deferral a `Hand-off` ID a later day must cite. The dashboard (`dashboard/build/spec-drift.py`) draws
  spec and code drift, breaks, evidence, hand-offs no day picked up, and tokens per day
  (`tooling/token-usage.py`).

It comes from a 43-day split of a monolith into services (its record is under `kit/`): 475 defect
entries, 455 of them in the agent's own specs, drafts and tooling. It was then piloted for five
days on a small Python CLI, and a third project ran 25 Days on it and changed it: its tooling and
dashboard are the kit's now ([kit/CHANGES.md](kit/CHANGES.md), item 142). What that evidence does and does not show is in
[kit/ASSESSMENT.md](kit/ASSESSMENT.md): a case study, not a comparison with a simpler workflow.

## Starting a project from it

1. Copy the kit without its history, from the kit's folder:
   `mkdir ../<project> && git archive HEAD | tar -x -C ../<project>` (copying the folder carries
   the kit's `.git`). There, delete `kit/` (`rm -r kit`) and start the history on `main`:
   `git init -b main`. The dashboard reads the branch `main` by name and stops without it.
2. Fill every `<!-- PROJECT: … -->` and `# PROJECT:`: `git grep -n "PROJECT:"` lists them (`CLAUDE.md`,
   `AGENTS.md`, the agents, `docs/procedure.md`, `docs/workflow.md`, `specs/README.md`, the PR
   template, `dashboard/build/pipeline/sources/spec_drift_common.py`, `tests.yml`, `evidence.yml`
   and the three other workflows that replay checks (`dashboard.yml`, `recheck.yml`, `track-breaks.yml`), `tooling/gates/pre-push.py`,
   `tooling/tests/close/test_evidence_workflow.py`). Fill `plan.md`'s `<name>` and `<NN>`, and
   `dashboard/config.json`: a field is empty until the project has what it names (services, moved
   paths, an infra workflow, PR areas, frozen files, code under `tests/`). Three are the dashboard's:
   - `abilities`: what the product can do, each `{"key", "name", "role"}` and, optionally,
     `run_use`. A pull request's `Ability:` line names one of the keys; with `[]` it says "none".
   - `test_groups`: the project's own tests, each
     `["<key>", "<path regex>", "<name>", "<when it runs>"]`; left out, `tests/` is the one group.
   - `counted_from`: the Day a count starts at (`rehearsal`, `pr_checks`, `track_reviewer`,
     `catchable`, `defect_step`, `plan_lines`; `pr_times` takes a pull request's number), for a
     project that took a rule up later. Left out, each starts at 1.

   `test_count` is on: "Frozen files stay unedited" also fails a PR whose count of matching lines
   falls (`tooling/gates/invariants.py`). It counts Python's `def test_` lines; for another language
   change its two patterns, `files` and `test`.
3. Put the project's own tests in `.github/workflows/tests.yml`, in the job "Project tests, shard 1":
   its setup and its test command. The job passes while `specs/` has no Day and fails once it has
   one, until the command is there. Put the same command in `PROJECT_TESTS` in
   `tooling/gates/pre-push.py`. pytest exits 5 when it collects no test, so land one test with it.
   The Evidence replay re-runs the days' checks and breaks after each close, so it needs what they
   need: put the install command the tests use (`python -m pip install -r doc/requirements.txt`,
   say, for a docs build) in the `PROJECT:` step of `.github/workflows/evidence.yml`. By default it
   installs `requirements.txt` when there is one; a changed step changes the install tests in
   `tooling/tests/close/test_evidence_workflow.py` too, which fail on `main` otherwise.
   If the project brings code files over 400 lines, or functions over 60, start the size list from
   it: delete `tooling/gates/code-size.json`, commit, run `python tooling/gates/code-size.py --update`
   and commit the list it writes. From then on the list only shrinks.
4. Write each day's spec from [specs/_template.md](specs/_template.md), as
   `specs/day-NN-<slug>.md`. At a stop (**Stop and evaluate.** in `plan.md`'s list) the next
   step waits until `plan.md` has a `## Course correction after Phase N` section, N the stop
   item's phase.
5. Optional: a tracker key, as a repository variable `JIRA_KEY` (Settings, Secrets and
   variables, Actions, Variables). "Compare the names" in `.github/workflows/pr-checks.yml`
   reads it; unset, no key is checked.
6. Set the repository variable `TRACK_RED_RUNNER` to `unittest`, `pytest`, `maven`, or `npm` before the first track. "Track tests seen red" runs each named test on the base and head. Unset, it fails any track or short spec that owns a `new` criterion, and passes branches that own none; an unknown value fails. Use unittest test names, pytest node IDs, Maven class names, or npm test file paths, respectively. For any other runner, set it to the command that runs one test, with `{test}` where the name goes (`./gradlew test --tests {test}`, `go test -run {test} ./...`): split as a POSIX shell would, run without a shell, and judged by its exit code alone, since there is no summary line to read. Non-zero on the base counts as red even when the base failed to build or load the test, so read the line each `seen red:` reports. The replay copies changed files under `tests/` only; test files elsewhere must already exist on the base. Code a test checks that lives under `tests/`, such as a fixture builder, is listed in `dashboard/config.json` as `code_under_tests` (regular expressions over the path) and is not copied in, so the base keeps its own. Runner dependencies must be available in CI. Evidence replay still resolves Python classes under `tests/`.

### Style check setup

Set `STYLE_CHECK_COMMAND` as a repository variable to a check-only command, and fill the matching placeholder in `CLAUDE.md`. For example:

- Python: configure `[tool.ruff]` in `pyproject.toml`, then use `ruff check . && ruff format --check .`.
  The kit's `tooling/` and `dashboard/` are in the kit's style, not yours, and fail a whole-tree lint: add
  `extend-exclude = ["tooling", "dashboard"]` under `[tool.ruff]`. For flake8 the kit ships `.flake8` with
  `extend-exclude = scripts,tooling,dashboard`; flake8 reads only the first of `setup.cfg`, `tox.ini` and `.flake8`
  with a `[flake8]` section, so if yours is in another, move the line there.
- JavaScript/TypeScript: `npx eslint . && npx prettier --check .`.
- Java: `mvn spotless:check`, or your Maven lint plugin's `check` goal with its rules file committed.

Put the first formatting of existing code in its own PR with an `Oversized:` line, never in a day's track.

Control activation in a copied kit (CI checks must also be required in branch protection below):

- **Track tests seen red:** applies to track and short-spec PRs that own `new` criteria; it
  fails them until the repository variable `TRACK_RED_RUNNER` is configured.
- **Frozen files:** active by default through `test_count` and the paths a `hold` in force freezes;
  `frozen` patterns in `dashboard/config.json` add the project's own (empty by default).
- **Evidence replay:** active by default after the closing merge, in `evidence.yml`, using
  `tooling/close/evidence.py` with the break manifest and `--json` report. The next session checks its
  post-merge result before advancing; see [closing instructions](specs/README.md#evidence-at-the-close).
  On a pull request the same check rehearses a closing branch's replay before the merge
  (`tooling/close/close-evidence.py --rehearse`); it blocks the merge only once required in branch
  protection.
- **Track breaks replay:** "A track's breaks replay" (`.github/workflows/track-breaks.yml`) reports
  on every pull request: a day's track replays its breaks and the day's earlier tracks' on Linux,
  and every branch checks that each closed Day's in-force breaks still apply. Required by name, it
  blocks a merge on a break that no longer replays (in the driver, Day 10's #151 and #152 merged
  with it red while it was not).
- **Auditor guard hook:** active by default in Claude Code sessions that load
  `.claude/settings.json`; guards the configured auditors' commands and stop state. It is a
  command guard, not a sandbox (`CLAUDE.md`, "The auditors").
- **Diff limit:** active by default in PR CI; `MAX_CHANGED_LINES=400` in
  `.github/workflows/pr-checks.yml`; an `Oversized:` line in the PR body turns failure into a
  warning, without checking approval.
- **Criteria keep their wording:** active by default in PR CI; criterion wording, tags and
  IDs must match the merge base except on `day-NN/spec-<slug>` spec-change branches.
- **Project behavior tests:** `tests.yml` passes with none until the first Day spec, then fails until
  the project's command is in it; require the check "Tests" in branch protection.
- **Code size and links:** active by default in PR CI; the size list is
  `tooling/gates/code-size.json`, and every Markdown file a PR touches has all its links checked.
- **A changed brief's case count:** passes until `specs/agent-cases/` holds cases for that agent.
- **Settings check:** `.github/workflows/setup-check.yml` runs `setup-check.py` each Monday. It needs
  the secret `SETUP_CHECK_TOKEN` and fails without it.

A green "not configured" check is not proof that project behavior was checked.
The post-merge evidence gate, the auditor guard's limits, the `Oversized:` override and the wait for "merged" are procedural and hold only while the maintainer and sessions follow `CLAUDE.md`.

### Which controls each agent gets

The hooks sit in `.claude/settings.json` and run for every session and inside every subagent;
each guard decides whom it acts on. Only the main session commits and opens pull requests, so
the CI checks gate its PRs, and every agent's work reaches `main` only through one.

| Agent | Tools | Hooks that act on it | What checks its work |
|---|---|---|---|
| main session | all | `step-guard.py` (after "merged": no subagent, repository edit, branch, commit, push or PR until a new session); `read-guard.py`; `cap-output.py`; `file-size.py` (names a file over its size limit); `session-size.py` (warns at 150k tokens of context, refuses nothing) | every CI check on its PRs; the maintainer's merge; the evidence replay after a close |
| implementer | Read, Edit, Write, Grep, Glob, Bash | `read-guard.py`; `cap-output.py`; `file-size.py` | the track-reviewer's read and the main session's diff review, full checks and breaks (`break.py`); then the PR's CI, "Track tests seen red" and the project's tests among them |
| plan-auditor, spec-auditor | Read, Grep, Glob, Bash | `auditor-guard.py` (writing git and `gh` commands refused; repository compared at its stop); `read-guard.py`; `cap-output.py` | the maintainer, who decides what becomes a PR |
| track-reviewer | Read, Grep, Glob, Bash | as the plan-auditor | the main session, which takes or leaves each finding; what it takes is counted apart (`found: track-reviewer`) |
| security-ops-, agentic-engineering-, architecture-auditor | Read, Grep, Glob, Bash | as the plan-auditor | the maintainer; the three reports are read side by side |
| defect-rater | Read | `read-guard.py` | `relabel.py compare` against the tags of the phase's Days, in its last closing PR |
| instrument-auditor, only when asked for by name | Read, Grep, Glob, Bash | as the plan-auditor | the maintainer |
| brief-improver, started only by `improve-loop.py` | Read, Grep, Glob | `read-guard.py` | the script, which counts its draft on the agent's cases; the maintainer |

`step-guard.py` is listed for the main session alone because it refuses starting a subagent
while its marker is set, so no new subagent works under it. `auditor-guard.py` reads the command, not what a program does
("The auditors", `CLAUDE.md`). The tools column is each agent's frontmatter in `.claude/agents/`.

On GitHub, in this order:

- Before the first push, Pages with source "GitHub Actions": every merge to `main` republishes
  the dashboard, and without Pages the first push's Dashboard run fails at "Publish to Pages"
  (404).
- A public repository, or a paid plan for Pages and branch protection on a private one.
- Nothing to set up for the `dashboard-data` branch: the first session's hook creates it with
  its first push (`dashboard/build/publish-counts.py`; it needs `gh`, logged in, to ask for the
  page's rebuild). It holds the counts only this machine can make and the re-check rows, and is
  never merged. Leave it unprotected: the hook and `recheck.yml` push to it.
- Before Day 1, branch protection on `main`: no one allowed to bypass it, and these checks
  required by name: "Description uses the template", "Diff stays reviewable", "Branch, title,
  commits and Jira keys agree", "Frozen files stay unedited", "Dashboard metric tests gate",
  "Criteria keep their wording", "A closed day's evidence replays", "Track tests seen red",
  "A track's breaks replay", "Plan links quote the plan's words", "A changed brief shows its case
  count", "Replaces: lines name real earlier criteria", "Style check", "Links in the Markdown
  touched", "Code size stays within limits", and the project's tests ("Tests"). The settings page offers only checks
  that have already run; the API takes any name. Write the rule to a file (a bash heredoc fails
  in PowerShell):

  ```json
  {"required_status_checks": {"strict": false, "contexts": ["Description uses the template",
    "Diff stays reviewable", "Branch, title, commits and Jira keys agree",
    "Frozen files stay unedited", "Dashboard metric tests gate", "Criteria keep their wording",
    "A closed day's evidence replays", "Track tests seen red", "A track's breaks replay",
    "Plan links quote the plan's words", "A changed brief shows its case count",
    "Replaces: lines name real earlier criteria", "Style check", "Links in the Markdown touched",
    "Code size stays within limits", "<the project's tests>"]},
   "enforce_admins": true, "required_pull_request_reviews": null, "restrictions": null}
  ```

  and run `gh api -X PUT repos/<owner>/<repo>/branches/main/protection --input <file>`. Leave
  "Require a pull request before merging" unticked: the API ties it to a review rule, and the
  required checks run only on pull requests, so a change still reaches `main` through one.
- "Every service is wired into compose and Prometheus" checks nothing until `services/` exists,
  and passes. A project with no services leaves it out of the required checks, or deletes the job.
- Add the repository secret `SETUP_CHECK_TOKEN`, a fine-grained token on this repository with
  "Administration: read", "Variables: read" and "Pages: read": the weekly settings check reads branch
  protection with it, which the workflow's own token cannot.
- "Track tests seen red" reports on every pull request; set `TRACK_RED_RUNNER` (item 6
  above) and require it by name too.
- Then run `python tooling/start/setup-check.py`: one line per item, `ok` or `FAIL`, for no one
  bypassing the rules and each required check above on `main` (classic protection or a ruleset), the
  project's tests among them, `TRACK_RED_RUNNER`, Pages built by GitHub Actions, and each Markdown
  file with a `<!-- PROJECT` placeholder left. It reads only, needs `gh` logged in as an admin of
  the repository, and exits 1 until every item is set up. In the kit itself, run it with
  `--kit`: the kit keeps its placeholders on purpose, and they become one `ok` line.

Locally: Python with `numpy` (and `pyyaml` for `tooling/tests/gates/test_service_wiring.py`), `node` for the
page tests, and `gh`, logged in; Playwright and Edge for the instrument-auditor alone. Before a
push, `python tooling/gates/pre-push.py --skip-tests` runs CI's checks here, one line each
([docs/procedure.md](docs/procedure.md#before-pushing)).

## A session's prompt

One session per step (`CLAUDE.md`). Replies are what a session costs: in the kit's first copy a
step ran about 80 replies at about 75k context each, 97% of it read from cache, so the number of
replies, not their size, is the lever. The prompt carries only the step, the baseline and the
stop. Lessons go in `CLAUDE.md`'s Pitfalls, where every session reads them; notes only a run of
sessions needs (a checklist, open items) go in a memory file the prompt names by path. In that
copy the prompt went from about 130 lines to 35, to the same effect.

```
Day NN track A: <what>, on `day-NN/track-a-<slug>` from fresh main. Under 400 lines.
Notes: <memory file> (read in parts with grep, not whole).
Baseline (check all in ONE shell command, print one line per item; if anything differs, stop):
- main at <sha>, clean tree
- main's CI runs passed, "Tests" with <N> tests
Token rules: batch independent calls in one reply; `pre-push.py --skip-tests` in the background; test and CI
output filtered to counts and failures; `gh pr checks <n> --watch > <scratch>/checks.txt`, then
print only the final `gh pr checks <n>`. Report each check, then stop. Don't merge: I merge.
When I say "merged" (I'll /compact first): pull main, check its CI runs, report them and the
next step, give the next session's prompt in this shape, and stop.
```

## `kit/`: the record of the copy

The kit was copied from a finished project and cleaned into this starter. `kit/` keeps that record,
for this repository only:

- [kit/SOURCE.md](kit/SOURCE.md): where every file came from, at which commit, with its hash, and
  how it has changed since.
- [kit/CHANGES.md](kit/CHANGES.md): the changes proposed and made, each with its decision.
- [kit/v2-manifest.md](kit/v2-manifest.md): each file's treatment when the pilot's tooling came
  back into the kit.
- [kit/v3-manifest.md](kit/v3-manifest.md): each file's treatment as the driver's tooling and
  dashboard came back into the kit, with the pull request that brings it (CHANGES item 142).
- [kit/ASSESSMENT.md](kit/ASSESSMENT.md): what the kit's evidence establishes, what it does not,
  and the next steps; the whole-workflow comparison is deferred for token cost (CHANGES item 91).
- [kit/replay/](kit/replay/README.md): a frozen replay set of 16 cases for the spec-auditor,
  development and held-out, with a checker and scorer; a reduced baseline of 7 is in
  [results](kit/replay/results.md).
- The source project's `CLAUDE.md`, `plan.md`, lab notebook and other data, in a folder of
  `kit/` named after it, and two of its day specs in [kit/examples/](kit/examples/), kept as
  references. They are not instructions for this repository. [kit/lessons/](kit/lessons/): the
  lessons its maintainer kept.
- `kit/starter-check.py`: what a copy starts with. It builds HEAD without `kit/` in a fresh
  folder and checks that the dashboard builds with no remote, that the page boots on the data
  built into it, and that no line names the source project. CI runs it on every pull request
  ("The starter names no project").
