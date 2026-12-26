# Working in this repository

This repository <!-- PROJECT: what the project does, e.g. migrates X to Y --> one day spec at a
time, and records what each day turned up. Three layers have to agree: [`plan.md`](plan.md) is the goal and
changes rarely; the day specs in [`specs/`](specs/) are the steps; the code is where the steps
land. The spec rules are in [`specs/README.md`](specs/README.md) and the template in
[`specs/_template.md`](specs/_template.md). This file is the working order and the lessons the
rules do not state. [`docs/workflow.md`](docs/workflow.md) draws it.

**Source of truth, when they disagree:** the code on `main` for what the system does; the merged
spec for what a day promised; `plan.md` for the goal. The dashboard, <!-- PROJECT: the tracker, e.g. Jira; with none, drop it and its comma --> and memory only record
the others: correct them, never the other way round.

## Starting

A person or an agent new to this repository: read `plan.md`, then run
`python tooling/start/behaviour-index.py` to see what the system does now, then `specs/README.md`; run
`python dashboard/build/spec-drift.py --out spec-drift.json` (it needs `numpy` and the `gh` CLI; or open
the dashboard) for the current day and next step; then ask for it, for example "start Day 12". Nothing merges without the
maintainer, and nothing starts after a phase ends until they say so.

## A day, in order

Not every change is a day: take the lowest rung of the [size-of-change ladder](specs/README.md#size-of-change)
that qualifies (area branch, short spec, day spec) and say which in the PR.

1. **Audit before writing anything.** On the first day of a phase, run the **plan-auditor**
   agent on the phase first: do the specs still add up to what `plan.md` wants from it, and
   does the code still match their premises? Then, every day, run the **spec-auditor** agent on
   the day: every check run on the code as it is, every `hold` tried to break, every claim
   counted. Both only report. Fix what they find in a **spec-change PR** first (a **plan-change
   PR** when the code shows `plan.md` itself is wrong, which should be rare):
   `day-NN/spec-<slug>`, titled `Day NN spec change: <what was wrong>`. Every criterion is tagged
   `new` (fails today; the spec says how) or `hold` (true today; broken on purpose once).
2. **One PR per track**, each branched from fresh `main` after the previous one merged. Never
   stack branches. `day-NN/track-<letter>-<slug>`, titled `Day NN track X: <what it does>`. A
   Track 0 holds the tests that must pass before and after the change, and lands first.
3. **A closing PR:** `day-NN/close-the-day`. Tick each criterion with its evidence (test or
   command, and the PR it landed in), add Notes to the spec, and update the Day entry and measurement
   table in [`docs/lab-notebook.md`](docs/lab-notebook.md) (the README keeps only its Findings). The sessions' counts are not committed (tokens,
   refusals, each gate's runs and cost beside what its `found:` lines caught): CI cannot read the
   transcripts or the guards' refusal log they come from, so a hook at each session's start and
   end counts them on this machine and pushes them to the `dashboard-data` branch
   (`dashboard/build/publish-counts.py`), where the page's build reads them. Before the close, run
   `python dashboard/build/publish-counts.py` once by hand and read its line: what it pushed, or
   "nothing new". Then relabel the
   day's defects blind: `python tooling/close/relabel.py blind specs/day-NN-*.md --out <dir>`, give
   `<dir>/blind.md` to the **defect-rater** agent, save its JSON as `<dir>/labels.json`, run
   `python tooling/close/relabel.py compare <dir>`, and put its lines in the PR with a decision on each
   disagreement: the tag kept, and why, or changed in the Notes. Commit the break manifest
   `specs/breaks/day-NN.json` with the actual mutation arguments, the `manifest:` lines the
   track PRs recorded (format and example in
   [`specs/README.md`](specs/README.md#evidence-at-the-close)); a track that ran its breaks with
   `break.py --record` committed it already, and
   `python tooling/breaks/break-lines.py --spec specs/day-NN-slug.md` checks the spec's `broken:`
   lines against it and prints the ones it lacks. After this closing PR merges,
   on fresh `main`, run
   `python tooling/close/evidence.py specs/day-NN-slug.md --ref main --json evidence.json` and retain
   the report for local runs. CI replays automatically after the merge; check its run in step 5.
   Replay finds a **merged closing commit**; squash-merged closing PRs count too. Keep **missing** evidence/report, **stale**
   inputs or closing commit, and **failed** replay checks separate; resolve each before
   advancing. Execution errors also block advancement; review reasons for inapplicable checks.
4. **After opening any PR, stop and wait for the maintainer to say "merged".** Do not start the
   next step, and do not start a new phase, until told.
5. **After a closing PR's "merged", check evidence before advancing:** run
   `gh run list --workflow evidence.yml --commit <sha>` for its merge commit, then
   `gh run view <run-id> --exit-status`. Require a completed successful run; a failed, missing,
   pending or cancelled run blocks the next step. Inspect its checks and retain its evidence
   artifact. This post-merge gate cannot block its own merge. The same check rehearses the replay
   on the closing PR, before the merge, and that one can be required ("Breaks on purpose", below).
   **After every "merged", refresh the dashboard before the next step:** the merge rebuilds the
   [public one](<!-- PROJECT: GitHub Pages URL -->) by itself (`.github/workflows/dashboard.yml`). On fresh
   `main`, run `python dashboard/build/spec-drift.py` and report the next step it prints. The page on
   GitHub Pages is the only dashboard; nothing else is republished.
   **Then stop.** Tell the maintainer to start a new session (or `/compact`) for the next step,
   with a one-line prompt for it, and do nothing more in this one. This holds after every
   "merged": a day's PR, a `tooling/` or other area branch, a spec-change PR, and a close whose
   next step is step 6. A hook enforces it (`tooling/guards/step-guard.py`): after a short "merged" it
   refuses subagents, edits inside the repository, branches, commits, pushes and PRs until a new
   session, `/clear` or `/compact`. In bearing, the rule alone was read past twice in a row
   (bearing D01.23, D01.24).
6. **When a phase's last closing PR has merged,** in a new session after step 5, on fresh `main`: run the
   plan-auditor on the phase that just ended and on the next (at <!-- PROJECT: the end of the last
   phase -->, the three end-of-phase auditors too), report, and stop. They never run inside the
   closing PR: they read what merged.

Tracks may run in a different order from the spec's table when one depends on another; say so in
the PR.

## One session per step

Every reply re-reads the whole conversation, and that re-reading is most of what the project
costs: in jobmatch-microservices, up to Day 17, 61% of the main sessions' context tokens were
read after a session had passed 300k, and 29% over the whole project
(`python tooling/token-usage.py --compare --repo <its path> --split 2026-09-28`). So a step starts in a fresh
session: after reporting the next step in step 5, suggest the maintainer start a new session for
it (or `/compact` if they keep this one), and stop: `tooling/guards/step-guard.py` refuses new work
until they do. Nothing is lost: the spec, `spec-drift.json`, this file
and memory carry what the next step needs. `python tooling/token-usage.py --simulate` prints what
a fresh session past 100k, 200k or 300k, or each tool result capped at 2k or 5k tokens, would have
saved on this machine's transcripts.

Output that lands in the main session is re-read by every later reply. Keep it small:

- <!-- PROJECT: build and test --> and CI logs: filter to the failures and the counts (`grep`, `tail`), or have a
  subagent read them and return the summary. Never print a whole log or report.
- Replies are the cost, more than their size: batch independent calls into one reply, and
  checks into one shell command that prints one line per item. Wait for CI with
  `gh pr checks <n> --watch > <file>`, then print only the final `gh pr checks <n>`.
- Read the part of a file you need (`offset`/`limit`, `grep -n`), not the whole file, unless the
  step changes all of it. Diffs: `--stat` first, then the files that matter. A hook enforces the
  first half ("Where things live").

## The auditors

`.claude/agents/plan-auditor.md` and `.claude/agents/spec-auditor.md`. Separate agents with their
own brief and a fresh context, so the session that implements is not the only one checking its
own specs: in this repository that session has read past its own errors more than once.

| When | Run | What it answers |
|---|---|---|
| first day of a phase, before anything else | plan-auditor | Do this phase's specs still deliver what `plan.md` wants, on today's code? |
| every day, before the spec-change PR | spec-auditor | Is every claim and check in this day's spec true, and can each check fail? |
| a phase's last closing PR has merged, on fresh `main` | plan-auditor | What did the phase change that the next one must know? |
| a stopping point `plan.md` names, before going on | plan-auditor, on the whole plan | Is `plan.md` still the right plan, and what has piled up that no day owns? |
| the closing PR of <!-- PROJECT: the last phase, and what ends it --> has merged, on fresh `main` | security-ops-auditor, agentic-engineering-auditor, architecture-auditor | Can the workflow take more autonomy safely; what does it show about agents; do its gates hold? |
| every close, after the Notes are written | defect-rater, on `relabel.py`'s blind file | Does a reader who did not write the day tag its defects the same way? |
| any time, by hand | either | "use the plan-auditor on Phase 3" |

Both check hand-offs: what earlier days' Notes and test comments defer to a later day. Nothing
else carries them forward, and that is where most gaps have come from.

The three end-of-phase auditors run once, on Opus, on fresh `main` after the closing PR of
<!-- PROJECT: the last phase, and what ends it --> has merged, beside the plan-auditor on the last phase and on the whole plan. Each runs from a fresh context and reads none of
the others' reports: their disagreement is part of the result.

"Read-only" is enforced as far as a hook can: `.claude/settings.json` runs
`tooling/guards/auditor-guard.py` on every Bash command and every subagent's stop. For the five
auditors with Bash (and the track-reviewer and the instrument-auditor, which it names before
their briefs arrive) it blocks a git command that changes a repository and a `gh` command that is
not a read, behind a wrapper too (`env`, `timeout`, `xargs`, `bash -lc`); one write passes, a
`git -C <absolute path> fetch` into another clone. At the auditor's stop it compares HEAD, the
refs, the stash, `git status` and a hash of each file `git status` names with what they were, and
sends the auditor back once if they changed; the main session and other agents
pass. It is not a sandbox: it reads the command, not what a program does (`python -c` that writes
a file gets through), and the stop sees only what git shows in this repository. The hooks sit in
the project settings, not the agents' frontmatter: the VS Code extension's Claude Code (2.1.312)
ignored frontmatter hooks. VS Code Copilot reads the same settings, ignores the matcher and sets
no `CLAUDE_PROJECT_DIR`; the hook command reads that variable in Python and passes without it, since a
missing script exits 2 and denied every Copilot tool call (seen in PR #58). An edit to `.claude/` takes effect in the next session, not this one.

Their findings are advice to the maintainer. What becomes a PR is the maintainer's call.

## The implementer

`.claude/agents/implementer.md`, on <!-- PROJECT: the implementer's model -->: the maintainer's
choice, so that code is written by a smaller model and everything else stays with the main session. For each track, the main session
writes the brief (files, changes, tests), sends it, and then does what the implementer does not:
reviews the diff, runs the full checks in "Before pushing", breaks the code on purpose, commits,
and writes the PR. Specs, audits, spec-change PRs and closing PRs stay with the main session. The
implementer never commits or pushes.

A brief that carries the spec's exact expected outputs lets the implementer finish in one pass.
Every track PR shows its new tests failing first (`specs/README.md`). When the tests live under
`tests/`, `dashboard/tests/` or `tooling/tests/`, or beside their scripts under `tooling/`,
`python tooling/breaks/seen-red.py --expect <regex> -- <the test command>` runs the branch's tests on
`main`'s code in a scratch worktree and prints the `seen red: ... → <what it reported>` line for
the PR; exit 1 means they pass there, or ran no test, or fail for another reason than `--expect`,
the spec's Red today, or a failure line holds what `break.py` refuses in a break's report (a
uuid, a pid, a commit hash, an absolute path, "[N chars]"): the test is rewritten then, before
the code, not at the break. Otherwise, without a Track 0 or an extra commit, stash the
code change (`git stash push -- <the code's directory>`), run the new tests on `main`'s code,
compare with what the spec says fails today, `git stash pop`, and put what they reported in the
PR. CI's "Track tests seen red" re-runs each `new` criterion's test this way when the
repository variable `TRACK_RED_RUNNER` names the project's runner (README, setup); unset, it fails
a track that owns a `new` criterion and passes the rest.

Re-count any number the implementer reports (lines, tests, entries in a file) before it goes in
a PR: in wordtally, Day 4's report said a list held 40 words; it held 45.

## Before pushing

- Run the check-only style command `<!-- PROJECT: style check command, e.g. ruff check . && ruff format --check . -->`; it must fail on unformatted code and never rewrite files.
<!-- PROJECT: build and test commands: anything the tests start that must be built first, and
every check CI runs that the local build does not -->
- Delete <!-- PROJECT: test report directory; with none, what to read instead, e.g. the runner's
  "Ran N tests" and "OK" lines, and that N is the count the change should give --> first and read
  the reports, not the exit code. A stale report from an earlier run looks like a pass.
- A test that passes before and after a change proves nothing until it has been seen to fail.
  Break the code on purpose, run it, record what it reported, revert. The break never merges.
  Record it in one line, `broken: <what> → <what it reported>` (`specs/README.md`): the
  dashboard reads no other wording. `tooling/breaks/break.py` does one break this way and prints the
  line: one exact replacement, the file's bytes put back, the command run without a shell, a build
  only with `clean`, the check run twice with the break in. It refuses a report that differs
  between the two runs or holds a pid, a uuid, a commit hash or an absolute path: have the test
  print a fixed word there (`<uuid>`, `<head>`), in a fixture too. Hand-run breaks have
  half-applied, skipped the compile, never started the build, and lost unstaged work. A break
  stopped before it put the code back leaves its lock, and the next run refuses on it: put the
  file back with `python tooling/breaks/break.py --restore`, never with `git checkout`, which takes
  unstaged work with it. Above the `broken:` line it prints `manifest: {...}`, the
  break's entry for the close's break manifest: put it in the PR beside its `broken:` line.
  Paste it as printed into the body file and check it with `gh pr view <n> --json body`: retyped
  or passed through a shell string, it loses a level of backslashes (`\s` for `\\s`) and no
  longer parses or matches (bearing D01.21). GitHub's rendered page drops one too: copy from the
  raw body. On a `day-NN/` or `change/<slug>` branch, run it with `break.py --record` instead,
  commit the manifest (`specs/breaks/day-NN.json`) with the code, and paste what
  `python tooling/breaks/break-lines.py` prints. CI's "A track's breaks replay"
  (`tooling/breaks/track-breaks.py`) replays the record, and the day's earlier tracks', on Linux on
  the PR's merge commit: a report recorded on Windows, or a find this track rewrote, fails there
  and not at the close. When CI's report differs, take it with `break.py --take-reports`; when
  it says an earlier Day's break "no longer applies", re-record or retire it in this PR
  ([Evidence at the close](specs/README.md#evidence-at-the-close)).
- "Frozen files stay unedited" also warns, and never fails, when a pull request removes a test or
  an assert from a test file already on `main`, though the count holds
  (`tooling/gates/lost-asserts.py`): say in the PR why each was removed.
- The PR diff must stay under **400 changed lines** (CI: "Diff stays reviewable"). If it does not,
  split the PR along a line where each part stands alone. An `Oversized:` line in the
  description turns the failure into a warning. <!-- PROJECT: each time Oversized: was used,
  with the PR, its size and why it could not split --> `main` is protected, so the check must
  pass before a merge.
- A grep criterion cannot tell a comment from code: do not name, in a comment, the thing the
  day's grep checks is gone.

## Stop and ask, do not patch

- <!-- PROJECT: the contract tests that must never be edited (their path), timing included: a
  new or longer wait, poll bound or timeout (`specs/README.md`); what may change around them -->
  That is the signal the spec's premise is wrong.
- <!-- PROJECT: anything applied that must never be edited (e.g. migrations), and what to do
  instead; with none, delete this bullet -->
- A criterion cannot be met as written. Record the departure; do not deviate silently.

## Where things live

<!-- PROJECT: where the data lives: migrations (where, applied as whom), database roles
and who creates them, the setup scripts -->
- **Measurement:** `python dashboard/build/spec-drift.py --out spec-drift.json` rebuilds the project
  dashboard's data from git and GitHub; `--build` writes the page (`dashboard/page/`) with it, and until the first day spec exists it shows example data under a banner; `--out` never does.
  Every merge to `main` republishes it to [GitHub Pages](<!-- PROJECT: GitHub Pages URL -->).
  What git and GitHub do not hold, the build reads from the `dashboard-data` branch and from
  nowhere else: the sessions' counts (`dashboard/build/publish-counts.py`, from this machine) and
  the re-check rows (`recheck.yml`, after every merge: each criterion in force, its break run again
  on that merge's code by `tooling/counts/replay-history.py`). With the branch or a file on it
  missing, the page says so and draws none of it. `recheck.yml` re-checks nothing until the branch
  holds rows: start the history once, by hand, with `replay-history.py --since <sha> --out <file>`
  and `publish-counts.py --put <file>`.
- **Plan links:** `python tooling/gates/plan-links.py` (CI: "Plan links quote the plan's words")
  checks `specs/plan/promises.json`, what `plan.md` commits to, against the plan's words, and each
  criterion's `Plan:` line against it (`specs/README.md`, "Rules"). The file is `[]` until the
  project writes its commitments; until then every criterion says `Plan: none — <why>`.
- **Whole-file Reads:** a PreToolUse hook (`tooling/guards/read-guard.py`) refuses a Read with no `offset`, `limit` or `pages` of a file over 8,000 bytes, and names its size and line count. Find the part with `grep -n` and read that range; to read all of it on purpose, give the `limit` it names. Edit works after a ranged Read. Images, PDFs and notebooks pass.
- **Refusals:** step-guard, read-guard and auditor-guard each append every refusal to `.claude/state/refusals.jsonl` (gitignored; `tooling/guards/refusal_log.py`). `token-usage.py` counts it into `refusals.json` on the `dashboard-data` branch, shown in the dashboard's "Hooks at work" table. Many of one kind mean a rule is read past or in the way: say so in the day's Notes.
- **Session size:** a PostToolUse hook (`tooling/guards/session-size.py`) warns the maintainer and the session when the context passes 150k tokens, and again at each further 50k. It refuses nothing: finish the step, then start the new session.
- **Long Bash output:** a PostToolUse hook (`tooling/guards/cap-output.py`) cuts stdout over 8,000 characters to its head and tail; the full output is in `.claude/tool-output/` (gitignored). Claude Code merges stderr into stdout, so a failing command's error comes back at the end of stdout with stderr `''`: it is cut, and the tail (last 3,000 characters) keeps it; the stderr guard only catches a separate stderr. An interrupted command is left whole, as is output of 30,000 characters or more, which Claude Code saves itself.

## Pitfalls this repository has already hit

- A small out-of-day behaviour change still needs a seen-red test: use [Short specs](specs/README.md#short-specs) when it qualifies.
- Claude Code refuses `rm -rf`, so a spec or brief that ends a command with it stops the
  session (a scratch virtualenv in the kit's workflow comparison). Leave a scratch directory in
  the session's scratchpad, remove it with `python -c "import shutil; shutil.rmtree('<dir>')"`,
  or let the build's `clean` delete old reports.
- A session reads its hooks once, at its start. Move or rename a hook's script in the checkout the
  session runs in and `python <the old path>` exits 2 for the missing file: every Bash, Read and
  Edit is refused until a new session. Move guards in a scratch worktree (`git worktree add`), and
  after the merge pull in a terminal before starting the next session (kit v3's layout move, CHANGES
  item 143).

What a session learns goes here, not into the next session's prompt: every session reads this
file. <!-- PROJECT: each pitfall this project has hit, one bullet each: what happened and
what to do instead. The bullets below came from the kit's first copy; keep those that hold. -->

On Windows, in Git Bash and PowerShell:

- The working tree may be CRLF (`core.autocrlf`): check `git ls-files --eol`, and expect git to
  rewrite a file it touches (a `git stash pop` does). Exact-string edits from a script fail on
  CRLF: use the Edit tool, or normalise and write the ending back. A test that writes a file
  writes bytes: text mode adds a carriage return and changes every count. `git show <sha>:<file>`
  prints LF: diffed against the CRLF tree, every line differs, so use `diff --strip-trailing-cr`.
- Windows PowerShell `Set-Content` and `Add-Content` can write in the system ANSI codepage,
  turning em dashes and arrows into `?`: write Markdown with `-Encoding utf8` or the Write tool,
  and read the saved file back as UTF-8 before committing.
- A path in JSON has its backslashes escaped: compare the parsed object, not the string.
- Long heredocs break in Git Bash, and PowerShell has none. Write commit messages and PR bodies
  to a scratch file (`git commit -F`, `gh pr create --body-file`); give the maintainer one-line
  commands, with any JSON in a file (`gh api --input <file>`).
- The Write tool will not overwrite a file this session has not read, even one a shell made.

Breaks on purpose:

- Name the exact test, and check that the run failed: an error in the setup proves nothing.
  Clear the language's caches first (Python: `PYTHONDONTWRITEBYTECODE=1`, no `__pycache__`).
- Run the break, then copy its `broken:` line from what `tooling/breaks/break.py` printed. A line
  written before the run differed from the report.
- On Windows, `bash` may be WSL's, which never starts the check ("execvpe(/bin/bash) failed"):
  name Git Bash by its full path (`"C:/Program Files/Git/bin/bash.exe" -c "..."`). `break.py`
  refuses such a run rather than record it. Git Bash rewrites a `/path` argument into a Windows
  path, and `break.py` refuses the find or replacement that holds one: run it with
  `MSYS_NO_PATHCONV=1`.
- A check judged by what it prints, not its exit code (`grep -c` exits 1 at 0, a count): pass
  `--expect-stdout <regex>`, its output without the break; break.py refuses if it does not match,
  or if it matches any output (`^$` under `re.M` does): for "prints nothing", `\A\Z`.
- On a CRLF tree, a `git diff --exit-code` check prints git's CRLF warning, and `break.py`
  reports that warning as the check's line: run `git -c core.safecrlf=false diff ...`.
- Replaying each manifest entry through `break.py` does not check the spec's `broken:` lines
  against the manifest. In bearing, the Day 10 close did only that, and the replay after its
  merge failed four lines (bearing D10.20): two breaks shared a name, two lines had no entry,
  one ended in "(close, D10.19)". The rules are in
  [Evidence at the close](specs/README.md#evidence-at-the-close). Before opening the closing
  PR, commit the close and run `python tooling/close/close-evidence.py --rehearse day-NN/close-the-day`:
  it replays the branch as its merge into `main` would, moves no ref, and writes
  `evidence-rehearsal.json`. CI runs the same on the PR ("A closed day's evidence replays"). On
  bearing's Day 10 branch as it stood before its merge, it fails those lines. It is not the replay
  after the merge, which step 5 still checks: `main` can move in between. It does not run the
  dashboard either: on a scratch clone where the branch is merged with
  `--no-ff -m "Merge pull request #0 from me/day-NN/close-the-day"`, run `spec-drift.py --out`: a
  "No evidence and PR cited together" flag on the day's criteria means the Evidence is
  worded so the dashboard does not count it (bearing D12.11 to D12.13, fixed by a spec change
  after the close).

The dashboard script and the PR checks:

- `dashboard/build/spec-drift.py` reads `main` by name: on a branch it shows `main`. To see a branch's
  effect, clone into a scratch directory, merge the branch with `--no-ff`, and run there. Pass
  `--cache <scratch>/c.json` by hand; `--build` and `--out` do not go together. Its output holds
  an en dash: grep it with `grep -a`.
- In a spec, put in backticks only identifiers, paths and commands; quote literal output. The gap
  reads backticked snake_case and camelCase names as code.
- CI runs `tooling/start/behaviour-index.py` to check `Replaces:` lines.
- Before pushing: `PR_BRANCH=<branch> PR_TITLE="<title>" python tooling/gates/pr-names.py main HEAD`,
  `git diff --numstat main...HEAD`, and `python tooling/gates/check-links.py` on each Markdown file
  touched. Re-read the PR body's counts and `broken:` lines. Never force-push without the
  maintainer's OK.

## Commits and pull requests

- Commit messages: a subject that says what changed, then why, and what was seen failing.
- PR descriptions follow `.github/pull_request_template.md`: what was built, why this approach
  (including what was broken on purpose and what it reported), contract impact, how to run, and
  the self-check. Spec-change PRs tick the `new`/`hold` line.
- Record mistakes, including your own, in the PR and the day's Notes. The corrections are part of
  what this repository measures.
