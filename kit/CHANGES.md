# Proposed changes

Items marked **Done** are applied; the rest are not. Each batch is one commit, chosen by the
maintainer, with the copied tests passing before and after. A done item names its batch; the
batch's commit subject starts `Batch N:` (`git log --oneline --grep '^Batch N:'`). Smallest and safest first. "Tests" says whether a copied test covers
the change today.

Baseline, at `9151c8f`: 6 of 8 copied suites pass. `test_relabel.py` (1 of 8 failing) and
`test_spec_drift.py` (1 of 69 failing) fail only because jobmatch files are missing (items 8 and 9).
`spec-drift.py` crashes in a repository with no remote (item 14).

## Small: ignores, text, dangling references

1. **`.gitignore`: `__pycache__/`.** Running `python scripts/test_*.py` leaves
   `scripts/__pycache__/` untracked. Add the line. Why: the kit's excerpt has only the dashboard
   cache. Tests: no.
   **Done in Batch 1.**

2. **`docs/dashboard/index.html`: the name.** Line 6 `<title>JobMatch Spec Drift</title>`, line 15
   `jobmatch-microservices` in the eyebrow. Change: a project name, from the same config value as
   items 11-12, filled in by `--build`. Why: every project's page says JobMatch. Tests: no.

3. **`docs/dashboard/dashboard.js`: the name.** Lines 587-588 write
   `jobmatch-microservices · Day …`. Change: as item 2. Tests: no.

   **Items 2 and 3 done in Batch 1, differently from the proposal:** fewer lines than a config value
   filled in by `--build` (the data carries no repository name). `dashboard.js` has one marked value,
   `const PROJECT = "jobmatch-microservices";  // PROJECT: …`, used for the eyebrow and the tab
   title; `index.html` has a neutral `<title>Spec Drift</title>` and an empty eyebrow, both set by
   the script. A project edits that one line. The tab title becomes `jobmatch-microservices Spec
   Drift` where it was `JobMatch Spec Drift`.

4. **`specs/README.md` line 75: dangling link** to `../docs/paper/success-criteria.md` (not
   copied; `check-links.py` reports it). Change: drop the link or name the idea it points to in
   place. Tests: no.
   **Done in Batch 1:** the link removed; the text `` `docs/paper/success-criteria.md` `` kept.

5. **`docs/lab-notebook.md`: three dangling links** (lines 3 and 1088 to `../README.md`, line 1095
   to `paper/success-criteria.md`). Change: none if the notebook stays jobmatch's record (flag J);
   otherwise replace it with an empty notebook template. Why: it is jobmatch data. Tests: no.
   **Done in Batch 1:** the three links removed, their text kept; the notebook stays jobmatch's
   record.

6. **Dangling paths in backticks.** `check-links.py` does not see these, because they are not
   Markdown links:
   - `.claude/agents/security-ops-auditor.md`: `docs/runbooks/deploy.md`, `scripts/db-setup.py`,
     `scripts/db-init/`, `scripts/deploy-preflight.sh`, `scripts/teardown-check.sh`,
     `scripts/write-secrets.sh`.
   - `.claude/agents/architecture-auditor.md`: `scripts/infra-checks.py`,
     `scripts/teardown-check.sh`.
   - `CLAUDE.md`: `scripts/db-setup.py`, `scripts/db-init/`. The template has these as a placeholder
     already.

   Change: in the two agents, replace the paths with a placeholder ("the project's deploy runbook
   and setup scripts"). Leave `CLAUDE.md` as jobmatch's reference copy. Why: an auditor told to read
   a file that does not exist reports a finding about the kit, not the project. Tests: no.

   **Done in Batch 1, as examples rather than placeholders:** the paths are kept and marked
   "jobmatch's, as examples" (security-ops: the Infrastructure bullet and the database-role
   scripts; architecture: `scripts/infra-checks.py`, `scripts/teardown-check.sh`); no other word
   changed. `CLAUDE.md` left as jobmatch's reference copy.

   **Known, checked by hand.** `check-links.py` is not extended. These backticked paths in the
   agents and spec rules do not exist in the kit (found by listing every backticked path with a `/`
   and testing it, Batch 1); each is jobmatch's, or a pattern rather than a file:
   - `architecture-auditor.md`: `scripts/infra-checks.py`, `scripts/teardown-check.sh` (marked),
     `services/identity-service/src/test/.../contract/`.
   - `implementer.md`: `db/migration`, `services/identity-service/`, `src/test/.../contract/`
     (P agent, wording kept, not marked).
   - `security-ops-auditor.md`: `docs/runbooks/deploy.md`, `infra/terraform/`,
     `infra/terraform/bootstrap/`, `scripts/db-init/`, `scripts/db-setup.py`,
     `scripts/deploy-preflight.sh`, `scripts/teardown-check.sh`, `scripts/write-secrets.sh` (marked),
     `services/api-gateway/`.
   - `specs/README.md`: `contract/`, `day-04/track-b-saved-jobs-tests` (a branch name),
     `docs/paper/success-criteria.md` (its link removed, item 4).
   - `CLAUDE.md`: `scripts/db-setup.py`, `scripts/db-init/` (jobmatch's reference copy).

7. **`templates/`: links that resolve only after the copy.** `check-links.py` reports 12 links in
   `templates/CLAUDE.template.md` and `templates/plan.template.md` (`plan.md`, `specs/`, …). They
   resolve once a template is copied to a project's root. Two are false hits on
   `](<!-- PROJECT: GitHub Pages URL -->)`. Change: none to the files. Say in a templates README
   that they are meant for the root. Tests: no.

## Tests that read jobmatch's own files

8. **`scripts/test_relabel.py` line 40, `PaperSampleTest`:** expects 82 defect entries and 11
   escapes in `specs/day-21..28` (82 != 0 in the kit). Change: skip when those specs are absent
   (`unittest.skipUnless`), or move the check to a fixture of two small specs. Why: it measures
   jobmatch's record, not the tool. Tests: it is the test.
   **Done in Batch 2, as a fixture:** `SampleTest` writes two small day specs (Days 21 and 22) with
   the qualified `found:` values older Notes use, and checks the same three things: 7 entries, 3
   escapes, none without a stage.
   - `broken: relabel.stage keeps a qualified found: value's "(...)" → AssertionError: Lists differ: [] != ['auditor (spec-auditor)', 'review (Track A)']`
   - `broken: relabel.made never reads a defect as made on an earlier day → AssertionError: 3 != 2`

9. **`scripts/test_spec_drift.py` line 739, `test_the_repositorys_plan_parses`:** reads the real
   `plan.md` and `specs/`, and hard-codes Phase 6's cut days `(29, 30, 31)`. In the kit,
   jobmatch's plan lists Days 17-43 but only Days 12 and 36 exist. Change: keep the test (every
   project wants "my plan parses") but drop the `(29, 30, 31)` literal, reading cut days from the
   plan instead. Why: it is the right check, with jobmatch's numbers in it. Tests: it is the test.
   **Done in Batch 2, as a fixture rather than by reading cut days from the plan:**
   `test_a_plan_and_its_specs_parse` writes a plan.md (Days 12, 11, 13; a stop after Phase 3 lifted
   by its course correction; Days 16-17 **cut**) and nine empty specs to a temp dir, reads them as
   the old test read the repository's, and checks the same two things. The cut days `(16, 17)` are
   the fixture's own.
   - `broken: run_order no longer takes a **cut** item's days out → AssertionError: Lists differ: [10, 11, 12, 13, 14, 15, 16, 17, 18] != [10, 11, 12, 13, 14, 15, 18]`
   - `broken: run_order no longer finds the course correction that lifts a stop → AssertionError: 15 is not None`

## CI jobs that are jobmatch's

10. **`.github/workflows/dashboard.yml` lines 15-19: `workflow_run` on `"Infra checks"`.** That
    workflow is jobmatch's `infra-ci.yaml`, not copied. In the kit the trigger never fires, so it is
    harmless but misleading. Change: remove the block, or name the project's own infra workflow
    from config. Tests: no.
    **Done in Batch 3, by a comment only:** GitHub fires `workflow_run` only for a workflow with that
    name, so with none the trigger is already inert; the block is kept, with a comment saying so. Not
    seen on GitHub (the kit has no remote).

11. **`.github/workflows/pr-checks.yml` job 4, "Every service is wired into compose and
    Prometheus" (`service-wiring.py`).** It reads `services/*`, `docker-compose.yml` and
    `observability/prometheus.yml`; with no `services/`, `os.listdir` raises and the job fails on
    every PR. Change: run it only when `docker-compose.yml` exists
    (`if: hashFiles('docker-compose.yml') != ''`), or move it out of the kit's default
    `pr-checks.yml`. Tests: `test_service_wiring.py` covers the script (7/7 pass), not the job's
    condition.
    **Done in Batch 3, on `services/` rather than `docker-compose.yml`:** the step running
    `service-wiring.py` has `if: hashFiles('services/**') != ''`. `hashFiles` is not available in a
    job-level `if:`, so the condition is on the step; `test_service_wiring.py` (fixtures only) still
    runs. Correction: run in the kit, the script fails first on the missing `docker-compose.yml`
    (`FileNotFoundError`), not in `os.listdir`. Not seen on GitHub (no remote).

12. **`.github/workflows/pr-checks.yml` job 3 and `scripts/invariants.py`: frozen paths.**
    `IDENTITY_TESTS` names `services/identity-service/.../nl/hackyourfuture/project/backend/`, and
    the migration pattern is `services/.+/db/…V*__*.sql`. In the kit it passes without checking
    anything. Change: read the frozen-path patterns from config (contract tests, applied
    migrations); with none set, the job says so instead of passing silently. Why: the rule
    "contract tests and applied migrations stay unedited" is process; the paths are jobmatch's.
    Tests: `test_invariants.py` (8/8) uses `IDENTITY = "services/identity-service"` and would need
    the same config.
    **Part done in Batch 3, the job only:** its compare step runs only
    `if: hashFiles('services/**') != ''`, so with no `services/` the step shows as skipped instead of
    passing after checking nothing. The frozen paths are still jobmatch's, written in
    `invariants.py`; the config part stays open. **Done in Batch 4** as item 57.

13. **`scripts/pr-names.py` lines 34, 37, 39: the Jira key `KAN-`.** Change: take the key prefix
    from config (or any `[A-Z]+-\d+`), with none meaning "no tracker". Tests:
    `test_pr_names.py` (12/12; 21 lines name `KAN`).
    **Done in Batch 4, as an environment variable with jobmatch's default:** `JIRA_KEY`, read like
    the script's other inputs (`PR_BRANCH`, …); unset or empty, it is `KAN`, so jobmatch's behaviour
    is unchanged. Empty counts as unset because an unset CI variable (`${{ vars.JIRA_KEY }}`)
    arrives as `""`. `pr-checks.yml` does not pass it yet: a project that uses another key adds it
    to the "Compare the names" step's `env:`. "No tracker" is not done. `test_pr_names.py`: 15/15,
    with and without `JIRA_KEY` set in the shell.
    - `broken: pr-names' default key is XYZ, not KAN → AssertionError: Lists differ: ['the description names KAN-6, not KAN-5'] != []`
    - `broken: an empty JIRA_KEY is taken as the key → AssertionError: 'KAN' != ''`
    - `broken: pr-names ignores JIRA_KEY → AssertionError: Lists differ: ['the description names ABC-7, not ABC-166'] != []`
    - `broken: pr-names ignores JIRA_KEY, run as a command → AssertionError: 1 != 0 : 0 problems over the branch, the title and 1 commits`
    - `broken: a close title's key prefix stays KAN whatever JIRA_KEY says → AssertionError: Lists differ: ['a Day 43 close comes from day-43/close-t[38 chars]97`'] != []`

## spec-drift.py

14. **`main()` line 1169: crash with no GitHub remote.** `gh repo view` exits 1 ("no git remotes
    found"); `run()` raises `CalledProcessError`, and nothing is written: neither `--out` nor
    `--build` produced a file in a two-commit scratch repository. Change: when `gh repo view`
    fails, warn and carry on with git only (no PRs, no runs, owner None), so a new project gets a
    page from its first commit. Why: Step 4 could not check the page, or whether its output names
    jobmatch, because of this. Tests: no; the tests call functions, not `main()`. Add one.
    - **Done in Batch 5:** `github()` holds `main()`'s three `gh` calls. When `gh repo view` fails
      (`CalledProcessError`) it prints `NO_REMOTE` to stderr with gh's message, and returns no PRs,
      no runs and the note; `main()` appends the note to `meta.caveats`, which the page lists, and
      to its last line. A missing `gh` (`FileNotFoundError`) is not caught. The test calls
      `github()`, not `main()`; the scratch run below is what checked `main()`.
      - `broken: github() lets gh repo view's failure through, as before → FAILED (errors=1)` (the
        error, read from the run: `subprocess.CalledProcessError: Command '('gh', 'repo', 'view', …)' returned non-zero exit status 1.`)
      - `broken: github() gives no note when there is no remote → AssertionError: Tuples differ: ([], [], None) != ([], [], 'No GitHub remote: read from git only, so[43 chars]ty.')`
      - `broken: github() says no remote when there is one → AssertionError: Tuples differ: ([{'n[39 chars] [], 'No GitHub remote: read from git only, so[43 chars]ty.') != ([{'n[39 chars] [], None)`
    - Owner and repo: spec-drift has no hard-coded owner or repo. It uses whatever `gh repo view`
      resolves, so it does not fall back to jobmatch's. The Pages URL appears only in `CLAUDE.md`
      (twice; placeholders in the template).

15. **Line 1063: `infra()` reads `gh run list --workflow infra-ci.yaml`.** It is wrapped in a try
    and returns empty runs when absent, so this is not a crash risk once item 14 is fixed. Change:
    take the workflow name from config, or none. Tests: `sd.infra` used once in
    `test_spec_drift.py`.

16. **jobmatch history tables:**
    - `RENAMED` (lines 69-70, PRs #296 and #298) and `MOVED` (lines 77-82, six directory moves by
      PR number, `backend/…` → `services/…`).
    - The Verify base `max(("backend", ""), …)` (line 926).

    Change: move them to a per-project data file (empty for a new project), and keep jobmatch's
    rows only as test fixtures. Why: they replay jobmatch's directory history; in another
    repository they match nothing, or match a coincidental PR number. Tests: `sd.MOVED` (2) and
    `sd.RENAMED` (3) are used in `test_spec_drift.py`.

17. **Lines 104-110: jobmatch's service map.** `SERVICE` (monolith packages → services), and
    `OWN_PACKAGE`/`IMPORT` on `nl.hackyourfuture.project.backend`, feed the "imports crossing
    services" metric. Change: config, or turn the metric off when unset. Tests: not directly.

18. **Lines 97-103: the day placeholders `PLATFORM`, `CLEANUP`, `CLOSEOUT`.** These are jobmatch's
    three unnumbered days (the platform step, the cleanup day, the close-out day), which
    `run_order()` recognises by words in plan.md's "Day-by-day specs" list. Change: keep the
    mechanism; document the words in `templates/plan.template.md`, or make the list
    configurable. Tests: yes (`sd.PLATFORM`, `sd.CLEANUP`, `sd.CLOSEOUT`, 4 each).

19. **`docs/dashboard/dashboard.js` line 574: `PHASES`, jobmatch's eight phase names.** Change:
    have spec-drift read the `### Phase N — <name>` headings from plan.md into the data, and have
    the page use them. Tests: no (the page has none); test the parsing in `test_spec_drift.py`.

## Process text kept word for word in the CLAUDE template

20. **`templates/CLAUDE.template.md`: jobmatch facts inside the process sections.** These were
    kept word for word as asked:
    - "up to Day 17, 64% …" (One session per step).
    - "Maven, surefire and CI logs" (output rule).
    - The end-of-Phase-7 / `terraform destroy` row of the auditors table.
    - "Haiku 5.5 (Haiku 4.5 up to Day 33)" (The implementer).
    - "Maven only with `clean`" and "never started Maven" (the break bullet; this describes what
      `break.py` does).

    Change: each becomes a placeholder or a general phrase. Item 6's agents go with the Phase 7
    row. Tests: no.
    **Done** in `dashboard/process-text` (item 65), except the break bullet's "Maven", still open there.

## Gaps the templates do not cover

21. **`templates/spec.template.md`: two parts of a full day it lacks.** Day 36 has both:
    - A provenance paragraph under the header ("Split from Day 33 by …").
    - A `## How the checks read the plan` section, saying how its criteria are checked.

    Change: add an optional `## How the checks work` section and a one-line "Origin" hint. Tests:
    no.

## Found while applying

22. **`scripts/break.py` on Python: a stale `.pyc` can stand in for the break.** Found in Batch 2.
    Two breaks of `spec-drift.py` in a row (`**cut**` → `**gone**`, then `after` → `before`) each
    made the file one byte longer, and both were written within the same second. Python's bytecode
    cache checks only the source's size and whole-second mtime, so the second run loaded the first
    break's `.pyc` and reported the first break's failure (`Lists differ: [... 16, 17 ...]`) as the
    second's. With `scripts/__pycache__` deleted, the second break reported its own failure
    (`15 is not None`). A break whose replacement has the find text's length, written in the second
    the source was last compiled, could likewise run the unbroken code. Not fixed here; every break
    in these batches ran with `PYTHONDONTWRITEBYTECODE=1` and `scripts/__pycache__` deleted first.
    Change, if wanted: have `break.py` run the command with `PYTHONDONTWRITEBYTECODE=1` and delete
    the broken file's cached bytecode before and after. Tests: `test_break.py` would need one.

23. **The scratch run (Batch 5): what a new repository's page shows.** A scratch repository made
    from the kit's working tree at Batch 5, with a toy `plan.md` (one phase, "First step", Day 1) and
    one toy spec (`specs/day-01-toy-file.md`, from `templates/spec.template.md`), two commits, no
    remote. `--out` and `--build` each wrote their file, in about a second each; stderr held only the
    `NO_REMOTE` line, with gh's "no git remotes found". Not fixed here:
    - **The branch must be `main`.** The first run, on the `master` that `git init` made, failed in
      `snapshots()`: `git log --first-parent main` exited 128 and nothing was written. After
      `git branch -m master main`, both files were written. `spec-drift.py` names `main` twice
      (lines 395 and 1064).
    - **Names of jobmatch:** 3 in the data, 4 in the page. The data's come from copied jobmatch
      files, not the script: `specs/day-12-jwt-issuance.md` (`jobmatch-identity`, `jobmatch-api`)
      and `docs/dashboard/deployment.json` (its domain). The page adds `PROJECT` (item 2), so the
      eyebrow reads `jobmatch-microservices · Day 01 of 3 · 1 merged PRs`.
    - **jobmatch content without the name:** the kit's example specs, Days 12 and 36, are listed as
      "ready" days; the tokens panel is jobmatch's `token-usage.json`; the deployment and
      conclusion panels are jobmatch's `deployment.json` and `docs/lab-notebook.md`; the roadmap
      labels phases 1, 2 and 7 with `PHASES` (item 19), "Modularise in place", "Gateway + JWT",
      "ECS + Terraform", where the toy plan says "First step"; panel text names jobmatch's four
      services, Days 1-4's contract tests, #310 and AWS.
    - **Commits without a PR:** both are titled `Initial commit: monolith + migration plan` and
      kind `origin` (line 399), and the eyebrow counts `N - 1` snapshots as merged PRs: "1 merged
      PRs" with none.
    - **Empty panels:** with no PRs, "Share of the gap closed by the spec" shows `NaN%`.
    The eyebrow's count, the `NaN%` and the day total are fixed in item 25. Still open, noted from
    the deployed kit page:
    - **A flat gap angle.** The name-gap angle is 70.8° at all 13 merges of the kit's data, first
      to last, so no PR has closed or widened it and the gap share has nothing to divide (it shows
      "–" after item 25).
    - **jobmatch's constants in `dashboard.js`.** `PROJECT` (`jobmatch-microservices`, item 2),
      `PHASES` (jobmatch's eight phase names, item 19) and `STOPS` (`[16, 20, 24, 28, 35]`,
      jobmatch's stopping points) are set in the page, not read from `plan.md`. Done in Batch 2
      (items 46-48).

75. **`scripts/spec-drift.py`: `kit/` read as the project's code.** Found on the kit's published
    page after Batch 1: #7 moved the name-gap angle from 70.8° to 61.81°, its first move (item 23).
    `code_counts()` greps every file but `*.md`, `data`, `screenshots`, `docs/dashboard` and
    `package-lock.json`, so it read `kit/page/jobmatch-data.json`, jobmatch's data, full of
    jobmatch's spec names, as code. `kit/` is the cleanup's tooling; a copy deletes it (item 72).
    **Done in `dashboard/kit-out-of-gap`.** Each place `spec-drift.py` reads the tree:
    - the gap's code side (`code_counts()`): `kit` excluded. On this repository #7's step is now
      0 (70.8° before and after it), was -8.99; coverage and name coverage at #7 and #8 fall back
      to #6's. No other row changes.
    - work kinds (`work_kind()`): `kit/` was `prod`, which feeds "Production code" and the test
      ratio; it is now `tooling`, as `scripts/` is: #7's 152 prod lines are tooling.
    - code churn: kept. It counts `scripts/` and `.github/` too; `kit/` is changed code like them.
    - hand-offs (`git grep` for `Day N`): kept. Only comment lines count; `kit/` has none, nor
      has `scripts/live-checks.py`, which Batch 7 moves to `kit/jobmatch/`.
    - service boundaries, test state, criterion scopes, spec files: kept. They read `.java`,
      `specs/` and `plan.md`, or paths a spec names; none is under `kit/`.
    The comparison stays 53 of 53: jobmatch's data is precomputed. Tests: new
    `test_a_file_under_kit_is_tooling_and_not_code_the_gap_reads`; 82 tests, was 81.
    - `broken: code_counts() greps kit/ as code, as before → AssertionError: 19.35 != 32.25`
    - `broken: work_kind() puts kit/ in prod, as before → AssertionError: {'spec': 0, 'context': 0, 'prod': 1, 'test': 0, 'tooling': 0} != {'spec': 0, 'context': 0, 'prod': 0, 'test': 0, 'tooling': 1}`

## Found on GitHub

24. **`scripts/spec-drift.py`: a planned day with no spec crashed the build.** The first push to
    `main` failed Dashboard's "Build the page": `KeyError: 18` in `next_step()`
    (`by_day[d]["status"]`). The kit's `plan.md` is jobmatch's; its run order lists Days 17-43 and
    only Days 12 and 36 have specs, so a planned day had no `by_day` entry. It reproduced locally,
    with the remote and without; the Batch 5 scratch run used a toy plan whose days all had specs.
    Any new project hits it: plan.md lists days before their specs are written. `settle()` had the
    same lookup for the first unfinished day; in the kit Day 12 comes first, so it did not crash
    there. Tests: no.
    **Done in `dashboard/planned-day-without-spec`:** `settle()` stops at a planned day not in
    `by_day`, as at a placeholder, so no day is active and the page shows "between days".
    `next_step()` counts it unfinished; when it is next, the step reads `Day NN: write its day spec
    (plan.md lists it, specs/ has none)`. Other days unchanged. New test
    `test_a_planned_day_without_a_spec_is_next_to_write`. A planned day skipped for good still
    reads as next until plan.md drops it or marks it **cut**.
    - `broken: next_step() looks up every planned day in by_day, as before → FAILED (errors=1)`
    - `broken: settle() looks up the first unfinished planned day in by_day, as before → FAILED (errors=1)`

25. **`docs/dashboard/dashboard.js`: three counts wrong on a new repository.** The deployed kit page
    read `Day 12 of 2 · 12 merged PRs` and showed `NaN%` for "Share of the gap closed by the spec".
    jobmatch's page computes the same fields right only because its history hid the bug: every row
    on its `main` but the first is a PR merge (431 of 432), its only `origin` row is that first
    one, where the gap loop starts after it, and every day it planned has a spec (42).
    - **Merged PRs were `N - 1`**, every commit after the first. The kit's `main` has 11 direct
      commits (5507876 to 2f24de3) before 2 PR merges. The count is now the rows with a PR, which
      is how `snapshots()` reads a PR (a `Merge pull request #N` subject) and what the page's
      `merged` list already held.
    - **The gap share summed `byKind[origin]`,** a key it does not have: `undefined + 0` is `NaN`.
      `origin` rows (the plan as written, a commit with no PR) are left out, as the kind charts
      leave them out (`["spec", "code", "close", "other"]`). With no gap closed, the share is
      "–", not `0 / 0`: the kit's gap is flat (item 23).
    - **The day total was the days with specs** (`days.length`: 2 in the kit). It is now the days
      in `plan.md`'s run order (`DATA.order`) together with the days that have a spec, so a cut day
      with a spec still counts: 21 in the kit, 42 in jobmatch as before.
    Not changed: `N - 1` "merges" in the gap note, the PR range and the conclusion; the
    "`done` of `days.length` days finished" lines in the today panel and the conclusion; and, on
    the kit's data, `drawLines()` throws in `lineChart()` (`end` is undefined), so the panels
    drawn after it are not, in node as on the page.
    Tests: new `PageTest` in `test_spec_drift.py`, one test per count, each with its own rows. It
    runs `dashboard.js` in node on a stub document and reads the eyebrow and the stat; it needs
    node. 74 tests, was 71.
    **Done in `dashboard/counts-on-a-new-repo`.** On jobmatch's live data the page gives the same
    as before: `between days · 431 merged PRs`, `-52%`, and with Day 35 set as the current day,
    `Day 35 of 42` both before and after.
    - `broken: the eyebrow counts every commit after the first as a merged PR, as before → AssertionError: 'between days · 4 merged PRs' != 'between days · 2 merged PRs'`
    - `broken: byKind adds every row after the first, origin included, as before → AssertionError: '–' != '-100%'`
    - `broken: the day total is the days with specs, as before → AssertionError: '· Day 12 of 6 ·' not found in 'jobmatch-microservices · Day 12 of 3 · 0 merged PRs'`

    **The throw, done in `dashboard/charts-on-short-history`.** `lineChart()` labelled each line's
    end with `pts[pts.length - 1]`, and a series with no point has none: `TypeError: Cannot read
    properties of undefined (reading '0')` at the label. On the kit's data it was "Service
    boundaries" (`moved`): `placed` is `{}` on all 14 rows, since no `.java` file is in a package of
    `SERVICE` (item 17), so the share is null throughout. "Tests per line of code" was next: the
    ratio is null below 1,000 production lines, and the kit has 1. The throw came in `setSel()`, after
    the `lines`, `cover` and `evidence-history` charts, so `moved`, `test-ratio`, `churn`, the
    `placed` line, "What each merge did to the gap" and "Where the corrections landed" were not
    drawn. In jobmatch's 432 rows every series of every chart has a point. "Pull requests per day"
    was drawn before the throw, as bare axes: none of the kit's PRs is on a `day-NN/` branch.
    - `lineChart()` skips a series with no point, as its bands already did.
    - `lineChart()` takes `empty`, the text it shows in the page's empty-state line
      (`<p class="load-error">`, as Tokens, Infrastructure and Deployment do) when no solid line
      has a point. "Service boundaries" and "Tests per line of code" give one.
    - "Pull requests per day" shows such a line when no day has a PR.
    On the kit's data the six panels now read: three drawn (gap per merge, spec and code, the
    corrections) and three empty-state lines (services, the ratio, PRs per day). On jobmatch's live
    data, before and after, all 53 boxes the page writes hold the same HTML and SVG, byte for byte,
    with no error (the page run in node on a DOM that keeps what is drawn, the selection at the
    last merge). `PROJECT` stays open (items 2 and 23).
    Tests: new `PageTest.test_a_short_history_draws_every_panel_or_says_why_not`, rows and days
    shaped like the kit's; 75 tests, was 74.
    - `broken: lineChart draws every series, as before, even one with no point → AssertionError: "Cannot read properties of undefined (reading '0')" is not None`
    - `broken: lineChart draws bare axes when no solid line has a point → AssertionError: '<p class="load-error">No service code yet' not found in '<svg viewBox="0 0 1000 190" …' : moved`
    - `broken: the per-day chart draws bare axes when no day has a PR → AssertionError: '<p class="load-error">No day has a merged pull request yet' not found in '<svg viewBox="0 0 1000 240" …' : perday`

26. **Found with item 25's throw fixed; not changed.**
    - **"Where the corrections landed" labels a commit with no PR `#null`:** its column labels
      write `"#" + r.pr`, not `prLabel(r)`. The kit's direct commits are columns; jobmatch's only
      such row is the first, which the heatmap leaves out.
    - **The `placed` line under "Service boundaries" reads `At #3: ` and stops** when the selected
      merge has no service code; the empty-state line above it says why. No jobmatch row has an
      empty `placed` (0 of 432), so a fix would not change its page. Change, if wanted: write
      nothing when `placed` is empty. Tests: no.
    - **The page tests do not run on a PR that changes only the page.** "Dashboard metric tests"
      (`spec-drift-tests.yml`) runs `test_spec_drift.py`, node included on `ubuntu-latest`, only when
      a PR touches one of the files in its `PATHS`, and `docs/dashboard/dashboard.js` is not one.
      Change, if wanted: add it to `PATHS`. Tests: no.
    - **One failing chart still blanks every panel drawn after it.** Each `draw*()` runs in one
      chain in `boot()` and `setSel()`; isolating each panel would keep a failure to its own box.
      Not done: it is a change of design, and a `try`/`catch` per panel would also hide errors
      unless it shows them.

27. **`.github/workflows/spec-drift-tests.yml`: the page tests now run on a PR that changes only
    the page** (item 26, third bullet). `docs/dashboard/dashboard.js` is added to `PATHS`, written
    as the other entries are: a `$`-anchored alternative with its dots escaped. Checked with the
    job's own `grep -qE`: it matches `docs/dashboard/dashboard.js`, and not `dashboard.css`,
    `index.html` or `xdocs/dashboard/dashboard.js`. No new step: the node page check is `PageTest`
    in `test_spec_drift.py`, which the job already runs on `ubuntu-latest`, where node is
    installed. A PR that changes this workflow runs the tests anyway, so this PR's own run does
    not show the filter works; the first PR after it that changes only `dashboard.js` does.
    **Done in `dashboard/panel-isolation`.**

28. **`docs/dashboard/dashboard.js`: each panel draws on its own** (item 26, fourth bullet). The
    two places the panels are called in order, the end of `boot()` and `setSel()`, call each
    `draw*()` through `panel(id, draw)`. When one throws, `panel()` sends the error to
    `console.error` and writes `This panel failed: <message>` into the panel's first box, in the
    page's empty-state line (`class="load-error"`; a `<caption>` when the box is a table, `tbl`),
    and the panels after it still draw. A panel is one `draw*()`, as the calls already split them:
    a throw in one of `drawLines()`'s seven charts replaces its first box, `lines`. The chart
    functions are not changed.
    On jobmatch's live data, before and after, all 53 boxes hold the same HTML and SVG, byte for
    byte, with no error and nothing logged.
    Tests: `DRAW` gives the page a `console` that records what `console.error` gets, and `drawn()`
    returns it and takes fields that replace the data's; new
    `PageTest.test_a_panel_that_throws_says_so_and_the_panels_after_it_still_draw`, verification
    that is not a list; 76 tests, was 75.
    - `broken: panel() draws without catching, so a throw stops the page, as before → AssertionError: 'V.filter is not a function' is not None`
    **Done in `dashboard/panel-isolation`.**

## Starter cleanup (proposed)

The goal is now a clean starter: copy the folder, fill in the placeholders, start Day 1. This
section is the inventory for it; nothing here is applied. Plan: (1) this inventory, (2) cleanup
batches, (3) a starter check, (4) a pilot on a toy project.

Baseline at `8ba8631`: the 8 suites pass, 133 tests (break 7, infra_summary 8, invariants 8,
pr_names 15, service_wiring 7, token_usage 4, relabel 8, spec_drift 76); the node page check
(`PageTest`, inside `test_spec_drift.py`) 5 of 5.

Kinds: **D** jobmatch's data, **C** a jobmatch value in code, **F** a feature only a jobmatch-like
project uses, **B** a jobmatch fact inside process text. "53 boxes" is the check the last PRs
used: jobmatch's live data, from its Pages page, run through the page in node, every box the
same HTML and SVG byte for byte. Files with no jobmatch markers: the PR template (but see item
68), `specs/_template.md`, `templates/plan.template.md`, `templates/spec.template.md`,
`check-links.py`, `dashboard.css`, `test_token_usage.py`, `test_infra_summary.py`.

Two kit bugs turned up, beyond the cleanup (items 38 and 39): each would break the pilot.

### D: jobmatch's data

29. **D, `plan.md`** (471 lines). Read by `spec-drift.py` (run order, stop, phase of each day, a
    spec-change PR's kind), the plan- and spec-auditor, and the page's roadmap. No test reads it
    (Batch 2). Proposal: move it to `kit/jobmatch/plan.md`; `templates/plan.template.md` becomes
    the root `plan.md` by `git mv`. The same for `templates/CLAUDE.template.md` (item 30).
    `templates/spec.template.md` is byte-identical to `specs/_template.md`: delete it, and
    `templates/` goes. Open: does `spec-drift.py --build` run with no `plan.md`, for the merge
    between the two moves (Batch 7)? Check it in Batch 7a.
    **Done** in `dashboard/data-out`: `plan.md` → `kit/jobmatch/plan.md`; its four link targets
    re-pointed (`audit-findings.md`, `../../specs/`), the texts kept. The open question: yes. In a
    scratch clone with this branch merged into `main`, `spec-drift.py` and `--build` run with no
    `plan.md` (a missing file reads as empty): 26 snapshots, 0 days, next step "Every day is done.",
    and the page draws with no error and no failed panel. The templates' move is Batch 7b's.
    `broken: none → a move and four link targets; check-links.py: 0 of 4 broken`
    **Done** in `dashboard/templates-in`, the second half: `templates/plan.template.md` → `plan.md`
    by `git mv` (0 lines); `templates/spec.template.md` removed (its sha256 is
    `specs/_template.md`'s), and `templates/` with it. Its two links resolve at the root (item 7: 2
    of 2 broken before, 0 of 2 after). `test_spec_drift.py`'s template test reads `plan.md`, and
    skips once it no longer starts `# <Project> plan`, so a project that fills its plan in does not
    fail it. `meta.phases` `[]` → `["<name>", "<name>"]`; `meta.stops` stays `[]` and `days` 0,
    because the list's days are `<NN>`: the roadmap shows its legend only and the next step still
    says "Every day is done." Filled (Days 1, 2 and 3-5, as the test does), the roadmap draws both
    `<name>` headings and the stop on Day 2.
    `broken: the root plan.md's list item lost its stop mark → AssertionError: Tuples differ: ([], ([1, 2, 3, 4, 5], None)) != ([2], ([1, 2, 3, 4, 5], 2))`
30. **D, root `CLAUDE.md`** (jobmatch's, 28 marker lines). Read by every session as instructions:
    the reason this session had to be told to ignore it. Proposal: move to `kit/jobmatch/`, and
    the template takes its place (item 29).
    **Done** in `dashboard/data-out`: → `kit/jobmatch/CLAUDE.md`; five link targets re-pointed
    (`../../specs/`, `../../docs/workflow.md`, `lab-notebook.md`), the texts kept. Found: Claude Code
    also loads a `CLAUDE.md` below the root, when a session reads files in its folder, so a session
    that reads `kit/jobmatch/` gets jobmatch's rules again. Not changed (the proposal named the path);
    a name Claude Code does not load (for example `CLAUDE.jobmatch.md`) would avoid it.
    `broken: none → a move and five link targets; check-links.py: 0 of 6 broken`
    **Done** in `dashboard/templates-in`, the second half: `templates/CLAUDE.template.md` →
    `CLAUDE.md` by `git mv` (0 lines). Its links resolve at the root: 2 of 8 broken, was 8 of 8;
    the two are item 7's `<!-- PROJECT: GitHub Pages URL -->` targets. Claude Code now loads the
    template as the root instructions.
    `broken: none → a move; check-links.py: 2 of 8 broken, item 7's placeholder targets`
31. **D, `specs/day-12-jwt-issuance.md`, `specs/day-36-ecs-services.md`.** Read by `spec-drift.py`
    as days of this repository: the kit's page lists them as "ready" (item 23). Proposal: move to
    `kit/examples/`, where `spec-drift.py` does not look (it reads `specs/day-*`).
    **Done** in `dashboard/data-out`. The kit's page lists no day now (`days` 2 → 0), and the
    footnote "Day run out of number order" is gone (`out_of_order` 5 → 0, with item 29).
    `broken: none → a move; spec-drift.py reads specs/day-* only`
32. **D, `docs/lab-notebook.md`** (1,118 lines). Read by `spec-drift.py`'s `conclusion()` (the
    `**Read … end of Phase N.**` paragraphs and the "What is being measured" table, on the page)
    and the plan-auditor ("Results to date"). Proposal: move to `kit/jobmatch/`; a new
    `docs/lab-notebook.md` of headings only: `## Results to date`, `## What is being measured`
    with an empty two-column table, `## Retrospective`. The headings are what the readers need.
    **Done** in `dashboard/data-out`, the move: → `kit/jobmatch/lab-notebook.md`; two link targets
    `../specs/…` → `../../specs/…`, the texts kept. `conclusion()` reads a missing notebook as empty
    (`conclusion.reads` and `.measured` → `[]`). The headings-only notebook is Batch 7b's.
    `broken: none → a move and two link targets; check-links.py: 0 of 6 broken`
    **Done** in `dashboard/templates-in`, the second half: a new `docs/lab-notebook.md` of the three
    headings, the table's header row (`Question`, `Evidence it will be judged on`) and no rows.
    `conclusion()` reads `reads` `[]` and `measured` `[]`, as with no file; the plan-auditor's
    "Results to date" is there.
    `broken: none → a new data file; conclusion() reads it as it read a missing one`
33. **D, `docs/audit-findings.md`.** Read by the fourth `CAVEATS` line (item 43), `plan.md` and
    `specs/README.md`'s map (item 63). Proposal: move to `kit/jobmatch/`.
    **Done** in `dashboard/data-out`. `broken: none → a move; no link or script reads its path`
34. **D, `docs/defects.md`.** SOURCE.md flags it P, but it is jobmatch's list of defects, Days
    1-43 (395 marker lines of 456). Read only by the lab notebook. Proposal: move to
    `kit/jobmatch/`; correct its SOURCE.md flag to J.
    **Done** in `dashboard/data-out`; SOURCE.md's flag is J. The notebook's two links to it still
    resolve, beside it. `broken: none → a move; only the moved notebook links to it`
35. **D, `docs/dashboard/token-usage.json`.** Read by `spec-drift.py`'s `tokens()` and the Tokens
    panel; `test_spec_drift.py` names its path only as a file the work kinds leave out. Proposal:
    replace with `[]`, which is what `token-usage.py` writes with no transcripts. The starter check
    shows whether the panel's empty state holds.
    **Done** in `dashboard/data-out`, the first half: jobmatch's file → `kit/jobmatch/token-usage.json`,
    so Batch 7b's `[]` is a new file at a free path. With none, `token_usage()` returns `[]` already
    (`tokens` 135 → 0) and the Tokens panel draws its empty state.
    `broken: none → a move; token_usage() reads a missing file as []`
    **Done** in `dashboard/templates-in`, the second half: a new `docs/dashboard/token-usage.json`
    holding `[]`; `tokens` stays `[]` and the Tokens panel its empty state.
    `broken: none → a new data file; token_usage() reads [] as it read a missing file`
36. **D, `docs/dashboard/deployment.json`.** `deployment()` returns None when absent, and the panel
    already says "Nothing deployed yet". Proposal: move to `kit/jobmatch/`.
    **Done** in `dashboard/data-out` (`deployment` → null). `broken: none → a move; deployment() reads a missing file as None`
37. **D, `lessons/`** (9 files, the maintainer's jobmatch memory). Read by nothing but README.md.
    Six are process lessons with jobmatch's evidence; `checks-before-push.md` is half Maven.
    Proposal: move to `kit/lessons/`. A new project starts with no lessons; its own memory
    collects them.
    **Done** in `dashboard/data-out`, the nine files; README.md names `kit/lessons/`.
    `broken: none → a move; nothing but README.md reads them`

### C: jobmatch values in code

38. **C, `spec-drift.py` line 61, `BREAK_LINE_FROM_PR = 310`. A kit bug.** `break_state()` returns
    "not measured" for any PR numbered under 310, so a new project's `broken:` lines are not read
    until its PR #310 (checked: `break_state('broken: x → y', 7)` is `not measured`). The page
    repeats the number: `dashboard.js` lines 479-483 ("Since #310", "before #310 are not
    measured") and `index.html` line 115. Proposal: the cutoff goes in the data
    (`meta.break_line_from_pr`), 0 in the kit (every PR measured), and the page writes the "before
    #N" sentence only when it is above 0. 53 boxes: kept, by giving the live data the field with
    310. Tests: `test_spec_drift.py` uses 310 in its PR fixtures; they get the field set.
    **Done** in `dashboard/starter-bugs`. 310 is when jobmatch's rules began to ask for the line:
    its #310 (`4d81fbd`, "one fixed line for break evidence, in place of three regexes") replaced
    regexes over free text, and PRs before it were never asked. The cutoff stays one marked value,
    `BREAK_LINE_FROM_PR = 0  # PROJECT: …`, written to `meta.break_line_from_pr`, until Batch 3's
    project file takes it; jobmatch keeps its results by setting 310 there. The page writes "Since
    #N" and the "before #N" line only when the field is above 0; `index.html` line 115 no longer
    names #310. The comparison gives jobmatch's data 310 and holds 53 of 53; without the field,
    only `breaks` differs. Tests: the one 310-dependent assertion sets 310 itself; new
    `test_a_new_project_reads_the_break_line_from_its_first_pr` and
    `PageTest.test_the_break_panel_names_the_first_pr_only_when_there_is_one`.
39. **C, `spec-drift.py` lines 543 and 547: a number under 10 is "a phase number". A kit bug.**
    `run_order()` drops every number below 10 from plan.md's "Day-by-day specs" list, so Days 1-9
    can be neither ordered nor stopped at (checked: `1. Phase 0: Days 3, 1, 2. **Stop and
    evaluate.**` gives `[1, 2, 3, …]` and no stop). The pilot's two or three days would hit it.
    Proposal: drop only the number after `Phase`; read every other number as a day. jobmatch's
    plan gives the same order (a test pins it with the Batch 2 fixture plus a Day 1-9 case).
    Data only: 53 boxes kept.
    **Done** in `dashboard/starter-bugs`. It told days from phases by size: every number under 10
    was a phase. Now the number after `Phase`, or a range after `Phases` ("Phases 6–7", which the
    tests' plan has), is dropped before the days are read, in `last` too; every other number is a
    day. jobmatch's phase numbers all follow `Phase`: "Phase 3:", "after Phase 7",
    "end-of-Phase-7". On jobmatch's plan and its 42 specs at the source commit, the old and new
    `run_order()` give the same order and no stop. Tests:
    `test_a_day_under_10_is_a_day_and_only_a_phase_number_is_not` (Days 3, 1, 2 with a stop, then
    4-5) and `test_jobmatchs_plan_runs_in_its_order` (jobmatch's list as it ended).
40. **C, `spec-drift.py` lines 97-103 and 1127-1132: the three unnumbered days** (item 18).
    `PLATFORM`, `CLEANUP`, `CLOSEOUT` are found by the phrases `numbered from`, `numbered after
    the last` and `close-out` in plan.md; `next_step()` then says "numbered from 38 (plan.md,
    Course correction after Phase 2)", "Course correction after Phase 5", "Phase 7 outcome".
    Proposal: keep the mechanism; `next_step()` quotes the plan's own line instead of jobmatch's
    section names; the plan template documents the list's grammar (`Phase N:`, `**cut**`,
    `**Stop and evaluate.**`, `numbered from N`, `numbered after the last`). Data only.
    **Done** in `dashboard/page-words`: the mechanism kept. `unwritten_lines(plan)` finds the item
    each placeholder comes from, as `run_order()` reads it; `next_step()` says `Day NN: write its
    day spec (plan.md: "<the item>")`, NN the `numbered from` number or the day after the last, as
    `unwritten()` gives it. The three constants' comments describe the grammar; the plan
    template's list comment adds `**cut**`, `numbered from N`, `numbered after the last` and
    `close-out`. jobmatch's data is unchanged: its next step is computed once, at its own build.
    - `broken: next_step() names the plan without quoting its item → AssertionError: 'Day [13 chars] day spec (plan.md)' != 'Day [13 chars] day spec (plan.md: "A step the plan adds, numbered from 20.")'`
41. **C, `spec-drift.py` lines 70-83, 927: jobmatch's directory history** (item 16): `RENAMED`
    (#296, #298), `MOVED` (six moves by PR number, `backend/…` → `services/…`), the Verify base
    `max(("backend", ""), …)`. Proposal: one project file, `spec-drift.config.json` at the root,
    empty in the kit (`renamed`, `moved`, `verify_bases`); jobmatch's rows become test fixtures
    under neutral names. Data only. Tests: `sd.MOVED` (2 uses), `sd.RENAMED` (3).
    **Done in Batch 3** (`dashboard/project-file`): `project_config()` reads the file; `renamed` and
    `moved` are lists of `[pr, old, new]`; `verify_bases` lists the bases before the root, which is
    always last (`VERIFY_BASES`, `("",)` when empty); `removal_history()` reads `MOVED` when called,
    not when defined. jobmatch's rows are `PROJECT` in `test_spec_drift.py`, under neutral names
    (`backend` → `core`, the services → `account`, `stock`, `orders`, `pricing`); `RemovalTest`
    reads it. `broken: project_config() reads "move", not the file's "moved" → AssertionError: 0 != 6`
42. **C, `spec-drift.py` lines 106-111, the docstring's lines 24-26: the service map** (item 17):
    `SERVICE`, `OWN_PACKAGE`, `IMPORT` on `nl.hackyourfuture.project.backend`, and `.java` only.
    Proposal: in the item 41 file (`services`: package → service; the package root); with none,
    the "Service boundaries" panel shows its empty state (item 25 already draws one). 53 boxes:
    kept (the live data carries the counts already made).
    **Done in Batch 3:** `services` (package → service) and `package_root` (dotted), two top-level
    fields, the simplest shape; `OWN_PACKAGE` and `IMPORT` are built from the root. `.java` only is
    kept. With none, `placed` and `crossings` are empty, as on this repository before.
    `broken: project_config() drops the file's services → AssertionError: Tuples differ: ({}, {}) != ({'orders': [3, 0], 'stock': [0, 2]}, {'orders>account': 1, 'stock>orders': 1})`
43. **C, `spec-drift.py` lines 126-127: a caveat citing jobmatch's audit** ("0.871 … 0.433 …
    AR-8"). Proposal: keep the first clause, drop the measurement and the reference. Data only.
    **Done** in `dashboard/constants-into-data`: "Name coverage counts test and tooling files as
    code." The test checks that clause, and that no caveat holds a digit or a `.md` file.
    - `broken: the caveat cites the audit, as before → AssertionError: 'Name coverage counts test and tooling files as code.' not found in [...]`
44. **C, `spec-drift.py` lines 328 and 400: two jobmatch habits.** `kind()` counts any
    `day-01/` or `day-02/` branch as code (jobmatch's first days had no track names), and a
    commit with no PR is titled `Initial commit: monolith + migration plan`. Proposal: drop the
    `day-0[12]` clause; use the commit's subject. Data only.
    **Done** in `dashboard/constants-into-data`: a merge is code when its branch or title says
    `track`; a commit with no PR keeps its subject (here: "Copy the workflow from
    jobmatch-microservices at 7cbae28, unchanged"). jobmatch's data is precomputed: 53 boxes kept.
    - `broken: kind() counts any day-01/ or day-02/ branch as code, as before → AssertionError: 'code' != 'other'`
45. **C, `spec-drift.py` lines 395 and 1064: the branch `main`** (item 23). Proposal: keep `main`
    (the CI, branch rules and CLAUDE.md all say it), and fail with one line saying the branch
    must be `main` instead of git's exit 128. README tells the copier `git init -b main`.
    **Done** in `dashboard/constants-into-data`: `snapshots()` checks for `main` first and exits
    with `spec-drift.py reads the branch main, and this repository has none: git branch -m main`.
    Line 1064 is `infra()`'s `gh run list --branch main`, a filter, not a lookup: unchanged.
    - `broken: snapshots() runs git log on a missing main, as before → AssertionError: 'git exited 128' != 'spec-drift.py reads the branch main, and [40 chars]main'`
46. **C, `dashboard.js` line 592, `PROJECT = "jobmatch-microservices"`** (item 2). Proposal:
    `spec-drift.py` writes `meta.project`, the repository name from `gh repo view`, or the
    folder's name with no remote; the page reads it. 53 boxes: kept, the live data given
    `project`.
    **Done** in `dashboard/constants-into-data`: `project_name()` (`gh repo view --json name`, else
    the folder of `git rev-parse --show-toplevel`) into `meta.project`; here `agentic-workflow-kit`.
    - `broken: the page names the project in a constant, as before → AssertionError: False is not true : jobmatch-microservices · between days · 0 merged PRs`
47. **C, `dashboard.js` lines 594-595, `PHASES`** (item 19). Proposal: `spec-drift.py` reads the
    `### Phase N — <name>` headings into `meta.phases`. On jobmatch's own plan the names differ
    from the constant in four phases (1 adds "(no network yet)", 5 "+ events", 6 lacks "(cut)",
    7 is "ECS on Fargate"), so the 53 boxes hold only with the constant's names given to the live
    data; the comparison says so.
    **Decision (maintainer, Batch 0 PR):** accepted: the four names change for jobmatch's data too; the comparison does not fake
    the old names, and the PR lists the boxes that change.
    **Done** in `dashboard/constants-into-data`: `phases()` reads `### Phase N — <name>` (em dash,
    en dash or hyphen) into a list by phase number, `""` for a number with no heading. The page
    escapes each name: the template's `<name>` would otherwise be a tag. The comparison gives
    jobmatch's data its plan's names; only `roadmap` differs (with item 48's stops).
    - `broken: phases() lists the headings in order, not by phase number → AssertionError: Lists differ: ['Lay the ground', 'Build it (later)'] != ['Lay the ground', '', 'Build it (later)']`
48. **C, `dashboard.js` line 596, `STOPS = [16, 20, 24, 28, 35]`.** jobmatch's phase-end tags;
    its plan names one stop (Day 28). Proposal: `meta.stops`, the days plan.md's list marks
    **Stop and evaluate** plus those under its "Stopping points" heading (the template's). 53
    boxes: kept with the five given to the live data. Open: should a stop be what the plan says,
    or every phase's last day, as the constant was?
    **Decision (maintainer, Batch 0 PR):** only what the plan marks. The plan template gets a way to mark them (Batch 2).
    **Done** in `dashboard/constants-into-data`: `stops()` is each list item marked **Stop and
    evaluate**, its last day, a stop since lifted included (`run_order()`'s stop is the one still
    in force). One mark, the list's: the "Stopping points" heading is not read, so the two cannot
    disagree; the template says so under that heading and documents the list under "Day-by-day
    specs". jobmatch: `[28]`. The legend reads "Stop and evaluate", was "Ends a phase".
    - `broken: stops() drops a stop a course correction lifted → AssertionError: Lists differ: [] != [2, 6]`
49. **C, `dashboard.js`: jobmatch text inside boxes.** Line 156 ("the monolith and the plan
    written for it"), 287 ("the Java packages in spec-drift.py's `SERVICE` map"), 310 ("still in
    the monolith"), 479-483 (#310, item 38), 687 ("before the evidence format (#55)"), 846
    ("infra-ci … touches infra/"). Proposal: neutral words, or the value from the data. **This
    cannot keep the 53 boxes byte for byte** where the words change in a box jobmatch's data
    fills (156, 310, 687). Open: allow a stated diff, those boxes only, listed in the PR?
    **Decision (maintainer, Batch 0 PR):** accepted: a diff in those three boxes only, listed in the PR.
    **Done** in `dashboard/page-words`: 156 "the code and the plan written for it"; 287 the
    packages under `services` in `spec-drift.config.json`; 310 "still in place", "in place";
    687 the title without "(#55)"; 846 "No infra summary on main yet: it appears after the infra
    workflow next runs on main." (479-483 were item 38's, Batch 1.) Two comments too (the run
    order's example, the ratio's 1,000 lines). Of the three boxes allowed, one differs on
    jobmatch's data, `evidence`, saved with `--write`; `readout` and `placed` draw jobmatch's last
    merge, which shows neither sentence. Not changed: the `moved` chart's label, "Share of the four
    services' main source lines under services/", is in a box the Decision does not allow; changed in `dashboard/moved-label` (kit PR #25), the Decision below.
    - `broken: the boxes say a part-moved service is still in the monolith → AssertionError: '<b>b[28 chars]es) · <b>orders</b> 40 lines out, 30 still in the monolith</p>' != '<b>b[28 chars]es) · <b>orders</b> 40 lines out, 30 still in place</p>'`

    **Decision (maintainer, `dashboard/moved-label`):** a stated diff in the `moved` box, that
    box only. **Done** in `dashboard/moved-label`: the label reads "Share of the services' main
    source lines in their own directories", no count and no path (the directory is
    `spec-drift.py`'s; the panel's prose in `index.html` names it). `test_the_boxes_words_name_no_project`
    checks the drawn box's `aria-label`; it failed on `main`'s label. `kit/compare-page.py`: 54 of
    54 before, 53 of 54 after (`moved` only), 54 of 54 once saved with `--write`.
    `kit/starter-check.py` 5 of 5 before and after.
    - `broken: the moved chart's label names the four services again → AssertionError: "Share of the four services' main source lines in their own directories" != "Share of the services' main source lines in their own directories"`
50. **C, `index.html`: jobmatch prose around the panels.** Lines 79 (four services, the monolith),
    94 (Days 1–4, the 1,000-line start), 115 (#310), 137 (infra-ci, Terraform, AWS, LocalStack,
    Days 32 and 36), 150 (Day 35, C35.16-17), 181 (`backend/`, job-service), 189 (Day 17,
    H28.1, Day 25's E1c, #298), 210 ("saved_jobs leaving jobs/", Maven-free but jobmatch's
    example). Proposal: neutral words. This text is outside the 53 boxes, so they hold; the
    starter check's marker search is what checks it. Open: is the 1,000-line start in line 94 a
    constant in `dashboard.js` too? Check in the batch.
    **Done** in `dashboard/page-words`: the listed lines (115 was item 38's) and three the list
    missed, of the same kind: 52 (Days 38-40 and 17), 170 (`GatewayHarnessIT`, #55, Day 9,
    #310), 201 (three jobmatch names as examples, dropped). The prose names the project file's
    fields (`services`, `infra_workflow`, `verify_bases`, `moved`) where it named jobmatch's
    values. The 1,000-line start is `RATIO_FROM` in `dashboard.js`; the prose keeps the number and
    gives a reason that is not jobmatch's Days 1-4. `PageProseTest` holds the markers it checks.
    - `broken: the deployment panel's prose names Day 35 again → AssertionError: Lists differ: ['Day 35'] != []`
51. **C, `pr-names.py` line 30 and 33-34: `KAN` and `AREAS`.** `JIRA_KEY` defaults to jobmatch's
    `KAN` (item 13); `AREAS` lists jobmatch's areas (`paper`, `trial`, `security`,
    `dependabot`). Proposal: no default key (unset is "no tracker": no key is checked); `AREAS`
    keeps the generic ones (`workflow`, `tooling`, `dashboard`, `docs`, `specs`, `plan`, `ci`),
    and the item 41 file may add more. Tests: `test_pr_names.py` names `KAN` in 45 lines; they
    set `JIRA_KEY=KAN` instead of relying on the default. `pr-checks.yml`'s job title "Branch,
    title, commits and Jira keys agree" stays (a required check's name; item 69).
    **Done in Batch 4** (`dashboard/check-inputs`): `JIRA_KEY` unset or empty, the key's text is
    `(?!)`, which matches nothing, so no key is checked and a `XYZ-97 ` title prefix is text;
    `AREAS` is the seven generic areas plus the project file's `areas` (a list of names, empty in
    the kit), read by pr-names.py's own `project_areas()`: a few lines, where sharing
    `project_config()` would import `spec-drift.py` and numpy into a CI job. The tests set
    `JIRA_KEY=ABC` (the escapes and samples renamed: `ABC-5`, `search-client`, `orders-consumer`);
    new `KeyTest` (unset or empty, set), `AreasTest` and a command test with no key; 16 tests,
    was 15. The docstring's history paragraph (#237, KAN-5, #321) is left for item 61-70's text.
    - `broken: with JIRA_KEY unset, pr-names checks any key → AssertionError: Lists differ: [] != ['the description names ABC-6, not ABC-5']`
    - `broken: project_areas() reads "area", not the file's "areas" → AssertionError: Tuples differ: ('research', 'security') != ()`
52. **C, `token-usage.py` lines 36-38: transcripts found by path.** The folder name is derived
    from the repository's own path, so a copy in another folder finds its own transcripts
    (checked: this folder gives `c--users-hackyourfuture-yusup-agentic-workflow-kit`, and
    `~/.claude/projects` has it in two cases, which the lower-cased compare covers). But the
    match is a prefix (`startswith`), to take in worktree folders: a sibling named with this
    one's name and more, such as `agentic-workflow-kit-pilot`, is counted as this project's too.
    Proposal: match the exact name, or the name followed by `--` (a worktree). The pilot must not
    sit in a folder whose name starts with the kit's until then. Tests: `test_token_usage.py`
    calls `count()`, not `transcripts()`; add one.
    **Decision (maintainer, Batch 0 PR):** fixed in Batch 1, as its third bug.
    **Done** in `dashboard/starter-bugs`: a folder is read when its name is this repository's, or
    that and `--` (a worktree under `.claude/worktrees/`). New `TranscriptsTest`: of the folders
    `<name>`, `<name>--claude-worktrees-a`, `<name>-pilot`, `<name>2` and `other`, only the first
    two are read. Item 73's last bullet (keep the project out of such a folder) is no longer needed.
53. **C, paths and names that locate this repository.** Checked: `spec-drift.py` takes owner and
    repo from `gh repo view`, and every `gh` call follows the remote; `.spec-drift-cache.json` is
    next to the script (`CACHE_FILE`) and ignored by git; the Pages workflow deploys to whatever
    repo it runs in. Written in: the Pages URL in root `CLAUDE.md` (item 30), `docs/workflow.md`
    line 78 (item 66), `lessons/spec-first-workflow.md` (item 37); the memory path
    `~/.claude/projects/*jobmatch-microservices*/memory/` in
    `agentic-engineering-auditor.md` line 35 (item 70). Proposal: each a placeholder, below.
54. **C, the tests' fixtures.** `test_spec_drift.py` (96 marker lines), `test_relabel.py` (13),
    `test_break.py` (4), `test_invariants.py` (10), `test_service_wiring.py` (10),
    `test_pr_names.py` (45) use jobmatch names as sample values (`identity-service`, `KAN-5`,
    `#310`). Proposal: each batch that changes a script makes its test's values neutral; the
    marker search (step 3) reads the tests too, so none is left.

### F: features for a jobmatch-like project

55. **F, the infra panel:** `spec-drift.py`'s `infra()` (`gh run list --workflow infra-ci.yaml`),
    `infra-summary.py` and its test, `dashboard.yml`'s `workflow_run` on "Infra checks", the
    "Infrastructure, as CI last checked it" panel. Already off when absent: `infra()` returns no
    runs, the panel says "No infra-ci summary on main yet". Proposal: keep, off; the workflow's
    file name in the item 41 file (none: `infra()` not called); neutral panel text (item 50).
    Removing it would drop a panel (the 53 boxes fall) and one of the 8 suites.
    **Decision (maintainer, Batch 0 PR):** keep, off when its inputs are absent.
    **The workflow name done in Batch 3:** `infra_workflow` in the project file; `infra(workflow)`
    returns no runs and asks gh nothing when it is empty. The check is inside `infra()`, not around
    its call in `main()`, so a test can see it; the effect is the same. The panel text: Batch 5.
    `broken: infra() asks gh when the project file names no workflow → AssertionError: Tuples differ: ({'ru[22 chars]e}, [('gh', 'run', 'list', '--workflow', '', '[108 chars]l')]) != ({'ru[22 chars]e}, [])`
56. **F, the deployment panel and `scripts/live-checks.py`.** The panel is off without
    `deployment.json` (item 36). `live-checks.py` checks jobmatch's Day 35 criteria (C35.16-17)
    on a host; no workflow runs it, and no test covers it. Proposal: keep the panel, off; move
    `live-checks.py` to `kit/jobmatch/` as an example a project rewrites.
    **Decision (maintainer, Batch 0 PR):** keep the panel, off when its input is absent.
    **Done** in `dashboard/data-out`: `live-checks.py` → `kit/jobmatch/live-checks.py`, its usage
    line naming the new path; `--out` still defaults to `docs/dashboard/deployment.json`, where
    `spec-drift.py` reads it. The panel's empty state ("the panel fills when a live check has
    written …") and its prose ("the project's live check") name no script, where both named
    `scripts/live-checks.py`; `dashboard.js`'s comment and `deployment()`'s docstring name the
    example. Tests: `PageTest.test_with_nothing_deployed_the_panel_names_the_file_and_no_script`
    (`drawn()` with no deployment) and `PageProseTest.test_every_script_it_names_is_in_the_repository`.
    `broken: the empty deployment panel names scripts/live-checks.py again → AssertionError: '<p c[56 chars]when scripts/live-checks.py has written docs/d[25 chars]</p>' != '<p c[56 chars]when a live check has written docs/dashboard/d[15 chars]</p>'`
    `broken: the deployment prose names scripts/live-checks.py again → AssertionError: Lists differ: ['scripts/live-checks.py'] != []`
57. **F, `invariants.py` and `pr-checks.yml` job 3** (item 12, part done). The frozen paths are
    jobmatch's (`IDENTITY_TESTS`, `services/.+/db/…V*__*.sql`); the step is skipped with no
    `services/`. Proposal: the frozen patterns in the item 41 file (`frozen`: contract tests,
    applied migrations); none set, the step prints "nothing frozen" and passes, in place of the
    `services/**` condition. Tests: `test_invariants.py` passes the patterns in.
    **Done in Batch 4** (`dashboard/check-inputs`): `frozen` is a list of regular expressions over
    the path, as `PROTECTED` was, so jobmatch's four move over unchanged; empty in the kit.
    `frozen_patterns(base)` reads them with `git show <base>:spec-drift.config.json`, the base's
    copy, so a PR that empties `frozen` and edits a migration still fails; none, it prints
    ``Nothing frozen: spec-drift.config.json sets no `frozen` patterns.`` and exits 0. The step's
    `services/**` condition is gone. The OK and failure lines say "frozen file", not "Day 1-4
    test"; the job's name stays (a required check). The tests' base commit holds jobmatch's
    patterns under neutral names (`account-service`, `com/example/core`, `CoreApplicationTests`);
    new `…test_with_nothing_frozen_it_says_so_and_passes` and
    `…test_the_patterns_are_the_bases_so_a_change_cannot_unfreeze_what_it_edits`; 10 tests, was 8.
    - `broken: with nothing frozen, invariants.py compares anyway → AssertionError: 'Nothing frozen: spec-drift.config.json se[22 chars]s.\n' != 'OK: no frozen file was modified, deleted [64 chars]).\n'`
    - ``broken: invariants.py reads the frozen patterns from the head, not the base → AssertionError: 'modified: services/account-service/src/main/resources/db/migration/V1__init.sql' not found in 'Nothing frozen: spec-drift.config.json sets no `frozen` patterns.\n'``
58. **F, `service-wiring.py` and `pr-checks.yml` job 4** (item 11, done as skip). Compose and
    Prometheus wiring for `services/*`. Proposal: keep, off as it is; its job name stays
    generic enough. Open: remove it from the default `pr-checks.yml` instead?
    **Decision (maintainer, Batch 0 PR):** keep it in `pr-checks.yml`, off when there are no services.
59. **F, `.gitattributes` lines 5-7: `mvnw` line endings.** Harmless without `mvnw`. Proposal:
    drop the three lines; keep `*.sh` LF.
    **Done** in `dashboard/process-text`: the three lines and the blank line before them dropped;
    `*.sh` LF kept. `broken: none → a checkout rule for files the kit does not have; nothing reads it`
60. **F, `break.py` lines 9, 17, 49-54, 75-76: the Maven rules** (`mvnw` as `mvnw.cmd` on Windows; a
    Maven command must `clean`). Inert for other commands. Proposal: keep; they are general
    lessons about stale builds that only fire on Maven.

### B: jobmatch facts inside process text

The process text stays word for word; only the fact becomes `<!-- PROJECT: … -->`. Where a
placeholder cannot carry it without rewording, the item says so.

61. **B, `.claude/agents/spec-auditor.md`.**
    - Lines 21-22: "For Maven: delete `*/target/surefire-reports` first, read the reports rather
      than the exit code, and run `../mvnw -B checkstyle:check` too." → "For
      <!-- PROJECT: the build tool -->: delete <!-- PROJECT: the test report directory --> first,
      read the reports rather than the exit code, and run <!-- PROJECT: the check CI runs that the
      build does not, e.g. a linter --> too."
    - Lines 38-39: "Day 13 left the `Secure` cookie flag to Day 16, which never saw it; the Phase
      0-1 audit found 8 of 19 such hand-offs dropped, half done or breaking early." This is
      evidence, not a fact a project fills in. **A placeholder cannot fix it.** Open: keep it as
      jobmatch's evidence ("In the project this kit came from, …", a rewording), or cut the
      clause.
    **Decision (maintainer, Batch 0 PR):** keep the evidence, prefixed "In jobmatch-microservices,", and change nothing
    else in the sentence.
    - Line 43: `grep -rniE "expires on Day|until Day|TODO day-" services frontend scripts
      --include=*.java --include=*.ts --include=*.py --include=*.yaml` → `… <!-- PROJECT: source
      directories --> <!-- PROJECT: --include for each source extension -->`.
    **Done** in `dashboard/process-text`, as proposed and decided. The prefix follows a colon, so
    it reads "in jobmatch-microservices,", lower case. `broken: none → text only`
62. **B, `.claude/agents/implementer.md`.**
    - Lines 27-30: "Run the tests the brief names, from `services/identity-service/`
      (`../../mvnw -B test -Dtest='...' -Dsurefire.failIfNoSpecifiedTests=false`) or with `-f
      services/api-gateway/pom.xml` for the gateway. Delete `*/target/surefire-reports` first …
      Run `../../mvnw -B checkstyle:check` too: `verify` does not run it, and CI does." → "Run the
      tests the brief names, <!-- PROJECT: from where, and the command that runs named tests -->.
      Delete <!-- PROJECT: the test report directory --> first and read the reports, not the exit
      code. <!-- PROJECT: any check CI runs that the test command does not, and the command -->."
    - Lines 35-36: "anything in `src/test/.../contract/` or the Day 01 harness self-tests, or any
      applied migration (`db/migration` V1–V16, or a module migration already on `main`)" →
      "anything in <!-- PROJECT: the frozen tests' path -->, or <!-- PROJECT: anything applied
      that is never edited, e.g. migrations -->".
    - Line 42: "Put an apostrophe in a Flyway baseline description." → `<!-- PROJECT: a pitfall
      of this project's tools, one line each -->`.
    - Line 53: "; checkstyle: <exit code>" → "; <!-- PROJECT: the extra check -->: <exit code>".
    - `plan-auditor.md` line 35 ("roles and migrations") is a general list: no change.
      `defect-rater.md`: no hit.
    **Done** in `dashboard/process-text`, as proposed; the pitfall placeholder stays a list item.
    `broken: none → text only`
63. **B, `specs/README.md`: jobmatch evidence inside the rules.** Lines 22-24 (Phases 0-1's
    three kinds of checks that checked nothing, Days 02, 08, 09), 29-30 (Day 08's query count),
    37 ("from #310 on", item 38), 41 and 44 (the paper's escapes, D22-017, D23-028), 46-57 (Day
    25's `AccountDeletionIT`, #441, `SavedCountAfterDeletionIT`), 59 ("from Day 21 on"), 72-76
    (the paper's §5.3, `docs/paper/success-criteria.md`, H1–H3), 80 (Days 21–28, 11 of 82), 84-89
    ("from Day 28's spec change on", "Specs before Day 28 keep their form"). **Most cannot be
    fixed by a placeholder:** they are evidence for a rule, and the dates ("from Day 21 on") are
    when jobmatch adopted it; for a new project each rule holds from Day 1, so the date is cut,
    not filled. Proposal: cut the date clauses (a starter has no "before"); for the evidence,
    open (as item 61). The process sentences around them stay word for word. The contract-test
    rule (46-57) also needs `contract/` → `<!-- PROJECT: the frozen tests' path -->`.
    **Decision (maintainer, Batch 0 PR):** the evidence is kept, prefixed "In jobmatch-microservices,", nothing else changed
    (as item 61); the "from Day 21 on" and "from Day 28 on" clauses are cut.
    **Done** in `dashboard/process-text`: nine evidence passages prefixed ("in" mid-sentence), the
    two clauses cut, both `contract/` → the placeholder. Also cut, as date clauses of the same
    kind: "(from #310 on)" (item 38) and "Specs before Day 28 keep their form". Kept: the last
    rule's "Specs written before the `new`/`hold` rule" (a rule for older specs, no jobmatch
    date). Extra: `spec-drift.py`'s comment "IDs, from Day 28's spec change on" → "IDs".
    `broken: none → text and one comment`
64. **B, `specs/README.md` lines 103-134: "Map to plan.md", "Provisional specs", "Stopping
    points".** jobmatch's data, whole. Proposal: each section's heading kept with a one-line
    `<!-- PROJECT: … -->` (the table's header row kept: Days | Phase | Outcome | Status).
    **Done** in `dashboard/process-text`, as proposed. `broken: none → text only`
65. **B, `templates/CLAUDE.template.md`** (item 20, still open), plus:
    - Line 11: "The dashboard, Jira and memory only record the others" → "The dashboard,
      <!-- PROJECT: the tracker, e.g. Jira --> and memory only record the others".
    - Lines 3, 56, 138: "the migration" → "the project" (a reword of one word each).
    - Line 57: "up to Day 17, 64% of the main sessions' context tokens were read after a session
      had passed 300k" is evidence (open, as item 61).
      **Decision (maintainer, Batch 0 PR):** kept, prefixed "In jobmatch-microservices," (as
      item 61).
    - Line 65: "Maven, surefire and CI logs" → "<!-- PROJECT: build and test --> and CI logs".
    - Line 82 and 89-91: "the end of Phase 7, before `terraform destroy`", "while the deployment is
      up, beside the plan-auditor on Phase 7" → "<!-- PROJECT: the end of the last phase, and
      what ends it -->" (item 70).
    - Line 97: "on Haiku 5.5 (Haiku 4.5 up to Day 33)" → "on <!-- PROJECT: the implementer's
      model -->".
    - Lines 114-116: "Maven only with `clean`", "never started Maven" describe what `break.py`
      does (item 60): keep, or "a build only with `clean`". Open.
    **Done** in `dashboard/process-text`, with item 20. Line 3 already held a placeholder, so two
    "the migration" changed. Lines 89-91 read "at `<!-- PROJECT: the end of the last phase, and
    what ends it -->`, beside the plan-auditor on the last phase and on the whole plan" (wording
    chosen here). Lines 114-116 kept, undecided. `broken: none → text only`
66. **B, `docs/workflow.md`.** Line 18 (CI node "tests, checkstyle,") → "tests, <!-- PROJECT:
    checks -->,"; line 70 ("Phase 7 ends, before `terraform destroy`") as item 65; line 78 (the
    jobmatch Pages URL) → `<!-- PROJECT: GitHub Pages URL -->`.
    **Done** in `dashboard/process-text`, with two departures. A comment cannot go in a Mermaid
    label, so line 18 reads "tests, checks,". The URL placeholder sits beside "dashboard", not in
    a link: `check-links.py` read `[dashboard](<!-- … -->)` as a broken link. `broken: none → text only`
67. **B, `docs/agent-workflow.svg` and `.png`.** The drawing says "checkstyle," "verify +
    checkstyle; read reports, not exit codes", "a Day 1–4 contract test needs an edit". **A
    placeholder cannot go in a picture.** Proposal: neutral words in the SVG ("the checks CI
    runs", "a frozen test needs an edit"), and the PNG made again from it. Open: how the PNG was
    made in jobmatch.
    **Decision (maintainer, Batch 0 PR):** find out how the PNG was made (its git log, any source file next to it, the
    docs that mention it). If it cannot be made again, a Mermaid diagram in Markdown replaces it.
    Decided in Batch 6.
    **Done** in `dashboard/process-text`. The PNG was Inkscape's export of the SVG (jobmatch
    4caddd5 added both, "and a PNG render"; its `tEXt` chunk reads `Software: www.inkscape.org`,
    at the SVG's 1400×970). Inkscape and the drawing's font, Architects Daughter, are not on this
    machine, so (maintainer, Batch 6) both files are removed and a Mermaid flowchart takes the
    image's place in `docs/workflow.md`: what the two diagrams there did not draw, the before-push
    break loop and "Stop and ask, do not patch". The SVG's 288 lines put the PR over 400; the
    maintainer chose `Oversized:` over a split. `broken: none → a picture's words; nothing reads them`
68. **B, `.github/pull_request_template.md`, "Contract impact".** "Does this change a mart the
    backend reads, or the shape of an endpoint? … tag the backend reviewer" is jobmatch's (a dbt
    mart). The heading is required by the template check. Proposal: keep the heading and "Say
    "None" if not"; the question → `<!-- PROJECT: what a contract is here, and who reviews a
    change to it -->`.
    **Done** in `dashboard/process-text`: the section's comment is the placeholder and "Say "None"
    if not."; the heading and "None" kept. `broken: none → the template check reads the heading only`
69. **B, `.github/workflows/`: comments and one job name.** `pr-checks.yml` lines 16-17 ("the Day
    1-4 tests"), 27 (KAN-5, KAN-6), 132 (job name "Applied migrations and the Day 1-4 tests stay
    unedited"); `spec-drift-tests.yml` lines 7-8; `dashboard.yml` lines 3-4 ("the migration
    dashboard", "where the migration stands"), 15 and 31 (infra-ci). Proposal: comments to neutral
    words; the job name to "Frozen files stay unedited" (item 57). A job name is what branch
    protection requires, so the README names the new one (item 73).
    **Done** in `dashboard/process-text`, the rename included (maintainer, Batch 6: they swap the
    required check before the merge). Line 27's KAN example is evidence: prefixed "in
    jobmatch-microservices,". Job 5's name, "Branch, title, commits and Jira keys agree", kept.
    New `JobNameTest.test_the_job_that_runs_it_is_named_for_frozen_files` in
    `test_invariants.py`: the job that runs `invariants.py` is named "Frozen files stay unedited".
    `broken: pr-checks.yml job 3 named as in jobmatch → AssertionError: Lists differ: ['Applied migrations and the Day 1-4 tests stay unedited'] != ['Frozen files stay unedited']`
70. **B, the three end-of-phase auditors** (`security-ops-`, `architecture-`,
    `agentic-engineering-auditor.md`). Their frame is jobmatch's ending: "Run once at the end of
    Phase 7, before terraform destroy", "the end of the whole migration", "A monolith migrated to
    microservices", the AWS and Terraform checks, the marked example paths (item 6). Proposal:
    "the end of Phase 7, before terraform destroy" → "<!-- PROJECT: the end of the last phase,
    and what ends it -->"; "the whole migration" → "the whole project"; line 23 of
    agentic-engineering → `<!-- PROJECT: what the project is -->`; line 35's memory path →
    `~/.claude/projects/<this project's folder>/memory/`; the AWS read-only rules kept as
    "on the cloud account, if any". **The security-ops Infrastructure and Application lists
    (lines 27-37, 48-51) are jobmatch's system, not a fact:** open: a placeholder list, or keep
    them as marked examples.
    **Decision (maintainer, Batch 0 PR):** a placeholder list, with jobmatch's list as an example in the comment.
    **Done** in `dashboard/process-text`, as proposed and decided. Wording chosen here: "while the
    deployment, if any, is still up"; "never apply or destroy infrastructure" for Terraform's two
    commands; "Do not touch the cloud account, if any" (architecture). Extras of the same kind,
    each a placeholder with jobmatch's as the example: security-ops' `aws sts` credential and
    `DEPLOY_ENABLED`, and architecture's gate and boundary lists. `broken: none → text only`
71. **B, `README.md`.** Says the kit is jobmatch's copy and points at jobmatch's references.
    Proposal: rewritten in Batch 8 for the person copying it (item 73).

### Batches

One PR each, under 400 changed lines, in this order. Each keeps the 8 suites and the node page
check green, and runs the 53-box comparison; where it cannot hold byte for byte, the item says so.

**Decision (maintainer, Batch 0 PR):** from Batch 1 on, the comparison holds byte for byte,
except the differences the PR names.

0. **The comparison, as a script.** It is run by hand today and not committed. `kit/compare-page.py`:
   fetch the jobmatch page (or read a saved copy), take its embedded data, add the fields later
   batches move into the data (`project`, `phases`, `stops`, `break_line_from_pr`: jobmatch's
   values), draw the page in node with the `DRAW` stub from `test_spec_drift.py`, and print the
   boxes that differ from a saved run. Files: `kit/compare-page.py`.
   **Done** in `tooling/page-comparison`. It reads a saved copy, never the network:
   `kit/page/jobmatch-data.json` (575 KB, one line) is the published page's `window.SPEC_DRIFT`
   value byte for byte, fetched on 2026-10-28; `kit/page/jobmatch-boxes.sha256` (4 KB, 55 lines)
   is the saved run: the error and what went to `console.error`, then each box's HTML as
   `<sha256>  <box>`, one box a line. Not JSON: GitGuardian read four `"token-…": "<hash>"` lines
   as secrets. The live page's own inlined `dashboard.js` draws the same 53 boxes as this
   repository's, with no error and nothing logged. A named difference is accepted by rewriting the
   saved run (`--write`) in the PR that names it; its diff is one line per box. CI runs it as
   `PageTest.test_jobmatchs_data_draws_the_boxes_it_drew` (skipped once `kit/` is gone), so
   `test_spec_drift.py` has 77 tests, was 76; `spec-drift-tests.yml`'s `PATHS` gains `kit/`'s
   script and fixtures. Two things the break showed: (1) hover tooltips are not boxes (`DRAW`'s
   `addEventListener` does nothing), so the comparison cannot see them: a first break, the Tokens
   tooltip's "context per reply", passed with 53 of 53 the same; (2) `break.py` quotes only the
   last line, so the summary line names the boxes that differ.
1. **The three kit bugs** (38, 39, and 52's prefix match: a decision of the Batch 0 PR) and
   item 45's error line. `spec-drift.py`, `dashboard.js`,
   `index.html` line 115, `test_spec_drift.py`.
   **Done** in `dashboard/starter-bugs`, the three bugs (38, 39, 52), plus `token-usage.py` and
   `test_token_usage.py`. Item 45's error line was not in the maintainer's brief for this batch:
   not done, still open.
   1b. **`kit/` out of the gap** (item 75). **Done** in `dashboard/kit-out-of-gap`.
2. **Page constants into the data** (46, 47, 48) and the data-only fixes (43, 44). `spec-drift.py`,
   `dashboard.js`, `test_spec_drift.py`.
   **Done** in `dashboard/constants-into-data`, with item 45, plus `templates/plan.template.md`
   and `kit/compare-page.py`. The comparison's `LATER` now holds what jobmatch's plan gives;
   `roadmap` alone differs, saved with `--write`: Phases 1, 5, 6, 7 renamed, Days 16, 20, 24
   and 35 no longer stops, the legend's "Stop and evaluate". 88 tests, was 82.
3. **The project file** (41, 42, 55's workflow name): `spec-drift.config.json`, `spec-drift.py`,
   `test_spec_drift.py`.
   **Done** in `dashboard/project-file`, with the three `broken:` lines under the items. The kit's
   file sets every field empty. On this repository, `spec-drift.py`'s output before and after
   differs in `now.generated` and `meta.provenance.script_edited` only. 53 of 53 boxes the same.
   92 tests, was 88.
4. **The checks' inputs** (51, 57): `pr-names.py`, `invariants.py`, their tests, `pr-checks.yml`.
   **Done** in `dashboard/check-inputs`, plus `spec-drift.config.json` (`areas`, `frozen`, both
   empty), with the four `broken:` lines under the items. On its own PR, pr-names read no key and
   invariants nothing frozen. 53 of 53 boxes the same. 153 tests, was 150.
5. **The page's words** (40's texts, 49, 50): `dashboard.js`, `index.html`, `spec-drift.py`'s
   `next_step()`. 53 boxes: a stated diff on items 49's boxes, if allowed.
   **Done** in `dashboard/page-words`, plus `templates/plan.template.md` (item 40's grammar), with
   the three `broken:` lines under the items. `evidence` alone differs, saved with `--write`; 53
   of 53 the same after. 156 tests, was 153.
6. **Process text** (61-70, 59): the agents, `specs/README.md`, `docs/workflow.md`, the SVG and
   PNG, the PR template, the workflow comments, `templates/CLAUDE.template.md`, `.gitattributes`.
   Needs the decisions on items 61, 63, 65, 70 first.
   **Done** in `dashboard/process-text`, with item 20 and the `broken:` lines under the items.
   Labelled `Oversized:` (the SVG's removal; the maintainer's choice over a split). 53 of 53
   boxes the same. 157 tests, was 156.
7. **The data out, the templates in,** in two PRs, because `git diff --numstat` counts a moved
   file as 0 lines only when its path is free: (a) `git mv` of items 29-37 and 56's script to
   `kit/jobmatch/`, `kit/examples/`, `kit/lessons/`, plus SOURCE.md and CHANGES.md to `kit/`;
   (b) `git mv` of the templates to `plan.md` and `CLAUDE.md`, the empty notebook and
   `token-usage.json` (item 35), and `templates/` removed.
   (a) **Done** in `dashboard/data-out`, in three commits: the 21 moves alone (0 lines), the
   readers (links in README.md, `docs/workflow.md` and the three moved files; the deployment
   panel's text, item 56), then this record. `check-links.py`: no file has more broken links than
   before (the move alone added 17). 53 of 53 boxes the same. 159 tests, was 157; `PageTest` 10
   of 10, was 9. For (b): `docs/workflow.md`'s `CLAUDE.md` and `plan.md` links point at the two
   templates until they move; (b) points them back at `../CLAUDE.md` and `../plan.md`.
   (b) **Done** in `dashboard/templates-in`, in three commits: the two moves and the removal alone
   (0 lines for the moves), then the two new files and the readers (`docs/workflow.md`'s two links,
   README.md's two lines naming `templates/`, the template test's path), then this record, with
   the `broken:` lines under items 29, 30, 32 and 35. On this repository, `spec-drift.py`'s output
   with the PR merged differs in `meta.phases` (`[]` → `["<name>", "<name>"]`), beside the merge's
   own `rows`, `now` and `meta.provenance.commit`. `check-links.py`: no file has more broken links
   than before (`CLAUDE.md` 8 → 2, `plan.md` 2 → 0). 53 of 53 boxes the same. 159 tests;
   `PageTest` 10 of 10.
8. **The starter check and the README** (72, 73).
   **Decision (maintainer, Batch 8 session):** item 72's marker search found 88 lines in 17 files
   outside `kit/`, so two PRs: (a) clears the hits that slipped through; (b) adds the check, which
   runs item 72's full list and exempts, path by path with a one-line reason each, what earlier
   Decisions kept: the marked evidence (the agents, `specs/README.md`, `CLAUDE.md`; items 61, 63,
   65, 70), the Maven rules (`break.py`, `test_break.py`; item 60), the infra panel's scripts
   (`infra-summary.py`, `test_infra_summary.py`; items 55, 56) and `PageProseTest.MARKERS`. The
   script is `kit/starter-check.py`; its job, "The starter names no project", runs on every PR and
   is not required until the maintainer adds it in settings; `drawn()` takes `page=`; the README
   drops item 73's folder-name bullet if item 52's fix still holds.
   (a) **Done** in `dashboard/starter-markers`: the fixtures in `test_service_wiring.py` and
   `test_spec_drift.py` renamed as Batch 3 did (`job-service` → `account-service` or
   `orders-service`, `identity-service` → `account-service`, `KAN-` → `ABC-`); comments and
   docstrings in `service-wiring.py`, `spec-drift.py` (`jobmatch`, `surefire`, `infra-ci`),
   `dashboard.js`, `pr-checks.yml` (item 69's marked example: the evidence kept, the name and keys
   dropped) and `pr-names.py`'s history (its keys dropped; the key itself was already `JIRA_KEY`,
   item 51). Extras of the same kind in `test_spec_drift.py`: `./mvnw -B` in two CI fixtures,
   `Ecs.java`, the plan sample's ECS, `jobmatch` in eight comments, and the two `test_jobmatchs_…`
   tests renamed `test_the_source_projects_…` (Batch 0's and item 39's Done lines keep the old
   names). `architecture-auditor.md`'s `checkstyle`, `flyway` and `identity-service` are inside
   item 70's "e.g. jobmatch's:" examples: left, for (b)'s agents exemption. Left: 39 lines in 10
   files, each in (b)'s exemptions, and `README.md`'s 4, which (b) rewrites. 53 of 53 boxes the
   same; 159 tests.
   - `broken: service-wiring checks no scrape target → AssertionError: 0 != 1 : 0 misses over 1 services` (the renamed fixture still fails on a miss)
   (b) **Done** in `dashboard/starter-check`, items 72 and 73, with the `broken:` lines under
   them. 53 of 53 boxes the same; 160 tests, was 159; `PageTest` 11 of 11, was 10.

### 72. The starter check (step 3)

A script, `kit/starter-check.sh`, and a job in `spec-drift-tests.yml` that runs it on every PR:

1. `git archive HEAD | tar -x` into a fresh folder, without `kit/`; `git init -b main`; one commit.
2. No `specs/day-*`; `plan.md` is the template (after Batch 7b it already is).
3. `python scripts/spec-drift.py --build` with no remote: it must write the page, and stderr hold
   only the `NO_REMOTE` line. In Actions, `gh` has no token and no remote, so this is the path a
   new project takes too.
4. The node page check on that page: every panel draws or shows its empty state, nothing goes to
   `console.error`, and no box reads "This panel failed". This needs `PageTest`'s `drawn()` to take
   a page path; small change in Batch 8.
5. A marker search over the copy: `git grep -niE` for `jobmatch`, `hackyourfuture`, `KAN-[0-9]`,
   `identity-service`, `job-service`, `api-gateway`, `mvnw`, `checkstyle`, `surefire`, `flyway`,
   `terraform`, `localstack`, `infra-ci`, `eu-west-1`, `\bECS\b`. It finds nothing. Left out, for
   false hits: `Day \d+` and `#\d+` (the rules' examples and the branch grammar), `migration` (a
   general word), `gateway`, `AWS`, `Java` (`TEST_PATH` names `.java`), `V1`. `Maven` is left out
   while item 60's rules stay in `break.py`; `mvnw` and `checkstyle` are not.

SOURCE.md and CHANGES.md: **move to `kit/`** with the lessons, jobmatch's examples and the two
scripts above. The README tells the person copying to delete `kit/` (one `rm -r kit`); the
marker search leaves it out. Excluding them would lose the record of what changed; keeping
them at the root would put jobmatch's history in every project.

**Done** in `dashboard/starter-check`, as Batch 8's Decision set it: `kit/starter-check.py`, not a
shell script, the same on Windows and in Actions. It makes HEAD without `kit/` into a fresh
repository (`git archive`, `git init -b main`, one commit) and runs steps 2-5 there; it prints a
line per step and exits 1 on the first that fails, its last line naming it. Step 2 checks only that
no `specs/day-*` is left: `plan.md` is the template since Batch 7b. Step 3 runs the copy's
`spec-drift.py --build` with `--cache` in its temporary folder; stderr must be the one `NO_REMOTE`
print (gh's reason in its brackets: one line with no remote, several with no token). With no infra
workflow `infra()` asks gh nothing, and `verification()` reads no runs as none. Step 4 is
`drawn(page=)` (a keyword: the page's inlined `dashboard.js` draws its `window.SPEC_DRIFT` line,
JSON reading fill()'s `<\/` as `/`; the fixture data moved into `page_data()`), with the new
`PageTest.test_a_built_page_draws_the_data_inlined_in_it`. Step 5 is the list above, `git grep
-niE`, with Batch 8's exemptions in `EXEMPT`, path by path with a reason each, and
`PageProseTest.MARKERS` by the lines of its assignment (read with `ast`). On this repository: 43
files, 47 boxes drawn, no hit; before the README's rewrite, step 5 named `README.md` (4 lines).
The job, "The starter names no project" in `spec-drift-tests.yml`, runs on every PR, outside the
`changes` job's `PATHS` and the gate's `needs`: not required until the branch rules name it. Its
step is skipped when `kit/starter-check.py` is absent, or a project copied from the kit would fail
it on every PR.
- `broken: the starter check no longer exempts scripts/break.py → 5. failed: 4 lines in 1 files name the source project: scripts/break.py`
- `broken: the starter check exempts none of PageProseTest.MARKERS's lines → 5. failed: 2 lines in 1 files name the source project: scripts/test_spec_drift.py`
- `broken: drawn(page=) reads the page's script but draws its fixture data, not the page's → AssertionError: Tuples differ: ("Cannot read properties of undefined (rea[48 chars], []) != (None, {'tip': '', 'stats': '\n  <div clas[20074 chars], [])`

### 73. What the README tells the person copying

- Copy the folder, `rm -r kit`, `git init -b main` (the branch must be `main`, item 45).
- Fill every `<!-- PROJECT: … -->`: `git grep -n "PROJECT:"` lists them (CLAUDE.md, plan.md, the
  agents, `specs/README.md`, the PR template, `docs/workflow.md`), and `spec-drift.config.json`.
- Optional: `JIRA_KEY` as a repository variable, passed in `pr-checks.yml` (item 51).
- GitHub: Pages with source "GitHub Actions"; a public repository, or a paid plan for Pages and
  branch protection on a private one; branch protection on `main` requiring the checks by name
  ("Description uses the template", "Diff stays reviewable", the names check, "Frozen files stay
  unedited", "Dashboard metric tests gate") and a pull request before merge.
- Locally: Python with `numpy`, `node` for the page tests, `gh` logged in.
- Keep the project in a folder whose name does not start another's (item 52), until that is
  fixed.

**Done** in `dashboard/starter-check`: `README.md` rewritten for the person copying, the bullets
above as steps, the five required checks by their current names, and `kit/` described as this
repository's record, its source-project folder named without its name (the marker search reads
the README). The last bullet is dropped: item 52's fix holds (`TranscriptsTest` passes). `JIRA_KEY`
is an instruction (add `JIRA_KEY: ${{ vars.JIRA_KEY }}` to "Compare the names"): `pr-checks.yml`
passes none today, and no Decision changes it here. `check-links.py`: 0 of 8 broken, was 0 of 9.
- `broken: none → text only; the starter check's step 5 reads it, and named it (4 lines) before the rewrite`

**Done** in `dashboard/jira-key-var`, the `JIRA_KEY` instruction: "Compare the names" passes
`JIRA_KEY: ${{ vars.JIRA_KEY }}`, so a project sets the repository variable and edits no
workflow; README step 5 says so. Unset, the variable arrives empty, which `pr-names.py` already
reads as no key (item 51), so a copy without it checks what it checked before. New
`KeyTest.test_compare_the_names_reads_jira_key_from_the_repository_variable`, failing on main's
workflow (`test_pr_names.py`: 16 of 17, now 17).
- `broken: the names step passes another variable as JIRA_KEY → AssertionError: 'JIRA_KEY: ${{ vars.JIRA_KEY }}' not found in '\n        env:\n          PR_BRANCH: ${{ github.head_ref }}\n          PR_TITLE: ${{ github.event.pull_request.title }}\n          PR_BODY: ${{ github.event.pull_request.body }}\n          BASE_SHA: ${{ github.event.pull_request.base.sha }}\n          HEAD_SHA: ${{ github.event.pull_request.head.sha }}\n          JIRA_KEY: ${{ vars.TRACKER_KEY }}\n        '`

### 74. What the pilot (step 4) must exercise

**Closed** (item 81). The `Oversized:` path, left open there, is **done** by a kit test (item
83). The hand-off panel's bug the pilot showed is **fixed** (item 82).

Each of these has never run in the kit; the pilot runs each once:

- A day end to end on `day-NN/` branches: the spec-change PR, one track PR, the closing PR.
  **Done** in the pilot's Day 1 (its #1, #4, #5).
- The plan-auditor (first day of a phase), the spec-auditor, the implementer on a track, the
  defect-rater on the blind file. **Done**, Day 1, all four.
- `relabel.py blind` and `compare`, with at least one tagged `Defect`. **Done**, Day 1: 6
  Defects, 5 tags changed after the compare (finding 20).
- `token-usage.py` on the pilot's own transcripts, and the Tokens panel filling. `token-usage.py`
  **done** (Day 1's close); the panel **done**: its live page holds 26 token rows, Days 1-5
  and unassigned (item 81).
- `break.py` on the pilot's code, its `broken:` line in a track PR, and the page reading it as
  "recorded" (item 38). **Done** (its #4).
- A PR over 400 lines failing "Diff stays reviewable", then passing with `Oversized:`. **Done**
  by a kit test, not a project: no pilot PR went over 400 lines (item 81), and
  `scripts/test_diff_limit.py` runs the step's own text (item 83).
- The panels a day fills: "Pull requests per day", the gap angle moving, the `new`/`hold` tags
  and the evidence behind the ticks, a hand-off with an ID picked up by the next day. **Done**,
  Days 1-5; H1.2 picked up by Day 3 (its #7), H1.1 and H3.1 by Day 2 (its #11). The panel's
  bug between days (item 81) is **fixed** (item 82).
- A plan whose order is not by number, with a stop on a day under 10 (item 39). **Done**: Days
  1, 3, 2, 4, 5, a stop after Day 3, decided in its #10 before Day 2's spec (#11).

### 75. What the pilot found

The pilot, wordtally (a small Python CLI copied from the kit at `563fc31`), ran its Day 1 and
numbered what the kit got wrong as it went: findings 1-28 and optimizations O1-O4. Three of its PRs
fixed kit files in place (#2, #3, #6). The rest are fixed here, in three PRs split by what they
touch: the page, the scripts, the text. Each fix has a test seen failing on `main` first and one
break with `scripts/break.py`.

**The page** (`dashboard/pilot-findings`):

- **wordtally #2 and #6, ported as merged** (findings 8, 12, 18, 25). The gap chart's merge strip:
  each cell runs halfway to its neighbours, clipped to the plot; with few merges the end cells ran
  off the card. The legend's out-of-order sample is the data's first out-of-order day that has a
  merge (`oooRun`), hidden when there is none; it said `D38*` whatever the data. Service boundaries
  with no service says "no service code." where it stopped after "At start:"; Removal checks with
  none says "None: …" where it drew a bare header; "Spec text since Sep 20" and the finding beside
  it use the first row's date; the out-of-order footnote names only days with a merge; `th.r` is
  out of the mono font ("Files read"); "migration" is out of the lede, the Tokens text and
  `dashboard.js`'s first line. PageTest's DOM stub has `querySelector` (finding 25: without it the
  legend fix failed the gap panel on any data with an out-of-order day, and the kit's data has
  none). The source project's data draws as before, except `lines` and `churn` (the strip cells:
  the first clipped at the plot's edge, the rest a float's last digit) and one new box, `ooo-key`,
  `D38*`; `kit/page/jobmatch-boxes.sha256` rewritten with `--write`, 54 boxes.
- **Finding 26: a page with no merged PR.** A fresh copy's one row put every chart's x at NaN
  (`lx` divides by N - 1), the gap axis at "NaN°" (0 to 0), the PR range at
  "#Infinity–#-Infinity", and "NaN% came from", "below Infinity%" and "NaN% of all edited" in
  the findings. One row now sits mid-plot, its strip cell spanning it; the axis has a 15° floor;
  the range is "0 merges"; the findings say "No gap has closed yet" and "No day reached yet" and
  use "–" for a share of nothing. The "undefined" texts the note lists came from a test row
  without `added`, `deleted` and `code_churn`; spec-drift.py writes all three on the origin row,
  so the test uses the row a fresh copy writes. `kit/starter-check.py` step 4 now also fails on
  NaN, Infinity or undefined in a box: on `main` it named 7 (`pr-range`, `findings`, `lines`,
  `cover`, `evidence-history`, `churn`, `deltas`).
- **Finding 28: singulars.** `many(n, noun)`: "1 day in", "1 spec-change PR", "1 code PR",
  "1 merge", "1 merged PR".

Tests: 8 PageTest and 2 PageProseTest tests, each failing on `main`'s page first (7 PageTest, both
prose tests, and the strip test, which wordtally's PR #2 had none of). The starter check's
step 4 cannot be broken against a fixed HEAD: its red run is the one on `main` above.

- `broken: the strip's cells not clipped to the plot → AssertionError: Lists differ: [(-381.0, 850.0), (471.0, 850.0)] != []`
- `broken: the legend's sample fixed at D38* → AssertionError: '<b>D38*</b>' != '<b>D02*</b>'`
- `broken: oooRun keeps a day with no merge → AssertionError: Lists differ: ['lines', 'cover', 'evidence-history', 'churn', 'deltas'] != []`
- `broken: Service boundaries with no service draws nothing after At → AssertionError: '<p>At start: </p>' != '<p>At start: no service code.</p>'`
- `broken: Removal checks with none draws the header row → AssertionError: '<thead><tr><th>Day</t' != '<tbody><tr><td>None: '`
- `broken: the stat's date fixed at Sep 20 → AssertionError: Lists differ: ['Sep 20'] != ['Mar 5']`
- `broken: migration back in the lede → AssertionError: Lists differ: ['index.html'] != []`
- `broken: th.r back in the mono font → AssertionError: Lists differ: ['th.r'] != []`
- `broken: lx divides by N - 1 with one row → AssertionError: {'lines': ['NaN', 'NaN', 'NaN', 'NaN', 'Na[223 chars]aN']} != {}`
- `broken: the gap axis has no 15 degree floor → AssertionError: {'lines': ['NaN', 'NaN', 'NaN', 'NaN']} != {}`
- `broken: the PR range drawn with no merged PR → AssertionError: {'pr-range': ['Infinity', 'Infinity']} != {}`
- `broken: the coverage finding drawn with no day reached → AssertionError: {'findings': ['Infinity']} != {}`
- `broken: the spec's share of the gap as 0/0 → AssertionError: {'findings': ['NaN']} != {}`
- `broken: the forward share as 0/0 with no spec edited → AssertionError: {'findings': ['NaN']} != {}`
- `broken: the share heading claims with no gap closed → AssertionError: Lists differ: ['No day reached yet'] != ['No gap has closed yet', 'No day reached yet']`
- `broken: many() plural for one → AssertionError: Lists differ: ['1 spec-change PRs', '1 code PRs', '1 days', '1 spec-change PRs', '1 code PRs'] != []`

**The scripts** (`dashboard/pilot-findings-scripts`):

- **`break.py`, finding 11: git's warning is not the report.** A `git diff --exit-code` check on
  Windows ends with "warning: in the working copy of …, LF will be replaced by CRLF" on stderr,
  and that was the line reported. `reported()` skips lines starting `warning: `.
- **Finding 14: options in the command.** `-- python -m unittest …` needed the `--`, and the
  help showed only `command [command ...]`. The command is `argparse.REMAINDER`: everything from
  its first word on is the command's; a leading `--` is dropped, so the old calls still work. The
  docstring shows a call.
- **Finding 15: an arrow in `--what`.** `BREAK_LINE` reads `<what>` up to the first arrow, so
  "if not paths: → if False:" was cut on the page (wordtally PR #1 recorded two such lines before
  break.py was ever the cause). `break.py` refuses `→` or `->` in `--what` before it changes anything.
- **Finding 16: no local path in the line.** A report quoting a temporary file carried
  `…\\AppData\\Local\\Temp\\tmp…` into the PR. `untemp()` writes the temp directory (as a path,
  a repr, or with `/`) and any of tempfile's `tmp` + 8 names, the path before it, as `<tmp>`. The
  names go first, and the directory only as a whole name: on Linux it is `/tmp`, which
  `/tmp2ewplof6` also starts with. The first push replaced it as a substring and drew
  `<tmp><tmp>2ewplof6`; CI on #20 failed on it, Windows (whose temp path occurs once) could not.
  The test now also calls `untemp()` with the directory patched to `/tmp`.
- **`spec-drift.py`, finding 2: before the first commit.** `provenance()` ran `git rev-parse HEAD`
  with `check=True`, which exits 128 in a repository with no commit; its commit is now None.
- **Finding 19: Python tests** (the maintainer's decision: Python support in `test_state`). It
  found a test only in a `.java`/`.kt` file named after its class, so every `CliTest.test_…` in
  `tests/test_cli.py` read "missing" and fell out of a finished day's evidence. A `.py` file on
  `TEST_PATH` now holds each class it defines (`PY_CLASS`); `@unittest.skip…` and
  `@pytest.mark.skip…` make it skippable, as `@Disabled` does a Java class.
- **Finding 24: a Note citing its hand-off.** Any Notes item with the day's ID was read as a
  hand-off, so wordtally's "… (H1.2)." listed H1.2 a second time. An item with its day's ID is a
  hand-off only when it is a `Hand-off` line (`HAND_OFF_LINE`, the form specs/README.md and the
  template give); one that only cites it is passed over.
- **Finding 27: the rules are not a spec** (the maintainer's decision: out of the vocabulary). 5
  of the 8 spec names wordtally's code "missed" were the source project's examples in
  specs/README.md and specs/_template.md. `trajectory()` leaves both out (`NOT_SPECS`).

Tests: 4 in `test_break.py` and 4 in `test_spec_drift.py`, each failing on `main` first (on
`main`'s spec-drift.py the provenance test errors, the other three fail). `kit/compare-page.py`:
54 of 54 boxes the same, before and after; the source project's data has no Python test, no
citing Note and no specs/README.md, so no box moves. break.py's own breaks ran on a copy of it in
a scratch folder: the break's lock would have refused every run of the file under it. The fourth
line shows the fix at work: the outer run wrote the temp path the inner test printed as `<tmp>`.

- `broken: break.py's reported() reads git's warning lines again → AssertionError: "broken: the guard removed → warning: in [51 chars]CRLF" != 'broken: the guard removed → 1 file chang[14 chars]n(+)'`
- `broken: break.py's command back to nargs="+" → AssertionError: expected ok but was broken') if 'broken' in t else print('1 passed')`
- `broken: break.py's arrow refusal switched off → AssertionError: 0 != 2 : if not paths: → if False:`
- `broken: break.py's untemp() left out of the line → AssertionError: '<tmp>' unexpectedly found in "broken: the guard removed → AssertionError: '<tmp>\\\\a.txt' != '[27 chars]<tmp>\\\\a.txt' in <tmp>\\a.txt"`
- `broken: untemp() replaces the temp directory inside a longer name → AssertionError: "'<tmp>/a.txt' in <tmp>/x, not <tmp>foo" != "'<tmp>/a.txt' in <tmp>/x, not /tmpfoo"`
- `broken: provenance() runs git rev-parse HEAD with check=True again → FAILED (errors=1)`
- `broken: test_state() reads no Python test file → AssertionError: {'CliTest': 'missing', 'RuleTest.test_word': 'missing'[87 chars]ing'} != {'CliTest': 'present', 'CliTest.test_counts': 'present[89 chars]ing'}`
- `broken: hand_offs() takes a Notes item citing its day's ID as a hand-off → AssertionError: Lists differ: [(3, 'H01.2', 'The conditio'), (3, 'H01.2', '**Hand-off**')] != [(3, 'H01.2', '**Hand-off**')]`
- `broken: trajectory() reads specs/README.md and specs/_template.md as specs → AssertionError: 5 != 2`

**The text** (`dashboard/pilot-findings-docs`):

- **README, starting a project.** The copy is `git archive HEAD | tar -x` into a new folder:
  copying the folder carried the kit's `.git` (finding 7). The marker list names
  `scripts/spec-drift.py` (`BREAK_LINE_FROM_PR`, finding 1). A step adds a workflow for the
  project's own tests, required with the others: the kit ships none (finding 5). Pages comes
  before the first push, whose Dashboard run otherwise fails at "Publish to Pages" (finding 6).
  Branch protection comes before Day 1, by the API with the rule in a file, since the settings
  page offers only checks that have run; "Require a pull request" stays on the settings page
  (finding 9). "Every service is wired…" passes with nothing to check: left out of the required
  checks, or deleted, with no services (finding 10).
- **README, a session's prompt** (O1, O2, O4): the step, the baseline as one command, the token
  rules and the stop, in a block; lessons in CLAUDE.md's Pitfalls, a run's notes in a memory file
  read by path; why: about 80 replies a step, the count the lever.
- **CLAUDE template.** The tracker, report-directory and "applied" placeholders say what to write
  with none (finding 3; the implementer brief's report directory and extra check too). The break
  bullet says "a build only with `clean`" and "never started the build" (finding 4, item 65's
  open bullet, by the maintainer's decision); `break.py`'s Maven rule stays. The implementer
  section names the stash red-first run and the brief with exact outputs (O3); "One session per
  step" names reply count (O4). Pitfalls says lessons go there (O1) and starts with the pilot's
  #3 bullets that are not its own: the CRLF bullet says "may be CRLF; check `git ls-files
  --eol`" (finding 13); the `git diff` CRLF bullet is left out, `break.py` skips the warning
  since `dashboard/pilot-findings-scripts` (finding 11); the `PROJECT` marker kept.
- **The rest.** `made` reads "the day whose work holds the defect, merged or not" in
  specs/README.md and the rater's brief (finding 20). specs/README.md shows one ticked criterion
  with its evidence and copied `broken:` line, each with its PR (finding 23). `.gitattributes`'
  comment names no container directory (finding 17).

Tests: none; the text has no test that reads it. `kit/starter-check.py` 5 of 5 and
`kit/compare-page.py` 54 of 54, before and after: no box reads these files.

- `broken: none → text only`

**Days 2-5, the scripts** (`dashboard/pilot-days-scripts`). wordtally ran Days 2-5 after the
three PRs above; its Notes and PR #20 (`69c419b`) hold items A-K, numbered on in the pilot notes
as findings 29-39. These are A-D; E-K, the text, follow in `dashboard/pilot-days-docs`.

- **A, `spec-drift.py`: `self.skipTest(`** (wordtally PR #20, finding 29). A Python test that
  skips itself from its body read "present". `SKIPPABLE` takes `.skipTest(` too.
- **B, a stop lifted under "Course corrections"** (Day 4 Notes, finding 30; the maintainer's
  decision: both). Only a "Course correction after Phase N" section lifted a stop, and the plan
  template's own "Course corrections" section is where wordtally (PR #10) put the stop's
  decisions: Days 2, 4 and 5 ran under "Day 03 is done: stop". `lifted()` also takes a "Course
  corrections" section that names Phase N outside its comment. The template's comment there and
  README step 4 name the exact heading. wordtally's entries name "Day 3 stop", not "Phase 0", so
  they would still not lift it: one word in its plan.md.
- **C, `break.py`: a command that started but never ran the check** (Day 3 Notes, finding 31).
  `bash` was WSL's, which printed "execvpe(/bin/bash) failed", exited 1, and got a `broken:`
  line. `not_run()` finds that line, a shell's "command not found" or cmd's "is not recognized",
  or exit 126 or 127, and the run is refused (2), nothing recorded. The CLAUDE template's
  "Breaks on purpose" names Git Bash by its full path.
- **D, `--expect-stdout <regex>`** (Day 4 and Day 5 Notes, finding 32; the maintainer's decision:
  one option, no inverted exit). A `grep -c` check exits 1 at its passing 0, so both days broke it
  through a wrapper. With the option, `caught()` judges by stdout: the break is caught when the
  regex no longer matches, whatever the exit code. A regex that never matches catches every
  break, so the CLAUDE template's bullet says to see it match once unbroken.

Tests: 4 in `test_break.py` and 2 in `test_spec_drift.py`, all 6 failing on `main`'s scripts
first (`not_run` and `caught` missing; on `main` the WSL line was recorded as "broken: the guard
removed → ERROR: execvpe(/bin/bash) failed"). C's and D's breaks are on the functions their unit
tests call, so `break.py` ran on itself without its lock in the way.

- `broken: SKIPPABLE without skipTest → AssertionError: {'CliTest.test_bash': 'present'} != {'CliTest.test_bash': 'skippable'}`
- `broken: lifted() reads no Course corrections section → AssertionError: Lists differ: [1, 1, 1] != [1, None, 1]`
- `broken: not_run() finds nothing → AssertionError: None != '<3>WSL (9) ERROR: CreateProcessCommon:55[51 chars]tory'`
- `broken: caught() judges by the exit code with --expect-stdout → AssertionError: True is not false`

**Days 2-5, the text** (`dashboard/pilot-days-docs`). E-K, findings 33-39 in the pilot notes,
from the same Notes and PR #20.

- **E, new tests seen red first, as a rule** (Day 4 and Day 5 Notes, finding 33). CLAUDE.md's
  stash method was prose: tracks #15 and #18 recorded their breaks but not their new tests
  failing on the code before the day, and each close ran it (`found: close`, twice). Now
  specs/README.md's `new` bullet asks the track PR for it and the close's Evidence for "seen red
  first on `<sha>`'s code" (the template's `new` line shows it), CLAUDE.md "The implementer"
  says every track PR shows it, and the PR template has a self-check line.
- **F, re-count the implementer's numbers** (Day 4 Notes, finding 34). Its report said a list
  held 40 words; it held 45, caught in review. CLAUDE.md "The implementer" says to re-count; the
  implementer's report gets a "Numbers" line and the PR template a self-check line.
- **G, the two tags with an example each** (Day 2 and Day 3 Notes, finding 35). A catch in the
  spec-change PR is `found: spec-change PR`, not `self`; the implementer's own draft is `made:
  Day NN`, not `none`. Days 1 and 3 wrote both wrong and Day 2 the first; the rater corrected
  each. In specs/README.md, after the three fields.
- **H, `diff --strip-trailing-cr`** (Day 2, C2.4 and its Defect, finding 36). `git show`'s LF
  lines against the CRLF tree counted 109 removed. Added to the CLAUDE template's CRLF Pitfall.
- **I, a check that bites on one system only** (Day 2 and Day 4 Notes, finding 37): the
  criterion says a local run there guards it, not CI. specs/README.md.
- **J, a diff base is a fixed SHA** (Day 2 Defect, Day 3 Notes, finding 38): `main` is the
  change once the track merges. specs/README.md, and the template's Verify placeholder.
- **K, parsed JSON; one Defect line per problem** (Day 5 and Day 2 Notes, finding 39). A Windows
  path in JSON is escaped, so Day 5 compared parsed objects: specs/README.md and a Windows
  Pitfall. Day 2 wrote the auditor's three findings as one line and split them at the close:
  specs/README.md's "one line per problem" names that case.

Tests: none; no test reads these files. `kit/starter-check.py` 5 of 5 and `kit/compare-page.py`
54 of 54, before and after.

- `broken: none → text only`

### Open questions

All decided by the maintainer in the Batch 0 PR, each under its item: 47, 48, 49, 52, 55,
56, 58, 61, 63, 65, 67, 70, and the comparison's rule under Batches.

- Items 61, 63, 65: jobmatch's evidence inside the rules: keep it, marked as jobmatch's, or cut
  it? A placeholder cannot carry it.
- Item 70: the security-ops lists of jobmatch's system: a placeholder list, or marked examples?
- Item 49: may Batch 5 change named boxes on jobmatch's data, with the diff stated?
- Item 47: the comparison gives jobmatch's data the constant's phase names, not what its plan's
  headings say; acceptable?
- Item 48: a stop is what the plan marks, or every phase's last day?
- Item 58: keep `service-wiring.py` off in `pr-checks.yml`, or take it out?
- Item 67: how was `agent-workflow.png` made?
- Items 55, 56: keep the infra and deployment panels (off), as proposed, or remove them, which
  loses the 53-box comparison and one suite?

## v2: Wordtally's tooling and dashboard

Plan: Wordtally `docs/agentic-workflow-kit-v2-plan.md`. Sources: Wordtally `82b4ce7`, the kit at
`6418ac3` (tree of `3f478ab`), file-level base `563fc31` (matched Wordtally's first snapshot
`df0c205` for every shared script, dashboard file and `pr-checks.yml`). Manifest:
[`v2-manifest.md`](v2-manifest.md).

### 76. Where both sides' behaviour met (steps 1-2)

- **Python test classes, both sides.** Wordtally (`69c419b`) and the kit (`b1b62c0`) each taught
  `test_state` to find Python classes. Kept the kit's: test paths only, indented classes, pytest
  skips. Wordtally's four page regressions were already in the kit, so its copies were dropped.
- **`evidence.py` against the kit's `break.py`.** The kit writes a temporary directory, its whole
  path, as `<tmp>`; `evidence.py` now applies the same rule to both reports before comparing.
  The kit refuses an arrow in `--what`, so a recorded break with one cannot run again:
  `evidence.py` reports it as could not run, with the refusal, not as passed. Changed behaviour:
  Wordtally's test expected such a line to pass.
- **Token rows from before agents were counted.** Wordtally's `token-usage.py` read `agent` from
  every kept row (a `KeyError` on the kit's older rows). A row without it keeps, as `unknown`,
  what it holds beyond the agents counted for its date, day and model: no count is lost and no
  agent is guessed.
- **`.gitignore`:** `spec-drift.json`, the dashboard's generated data, and `.env`.
- **The page comparison** (`kit/compare-page.py`, and its test in `test_spec_drift.py`) reported
  8 boxes changed or new after these steps. Reviewed box by box in step 5 and saved with
  `--write` there (item 79).

### 77. A new project starts empty; the track check is opt-in (step 3)

- **What a copy starts with.** Checked on a scratch commit of the candidate (`kit/starter-check.py`,
  5 of 5 steps, 50 boxes drawn): `token-usage.json` is `[]`; no `evidence-checks.json` (the page
  says "Not checked: no report", where a `{}` or `[]` would have read as a run); no
  `spec-drift.json` or cache; `specs/` holds only the README and template; the project file's
  settings are empty and `test_count` is absent, now described in the README's setup.
- **`TRACK_RED_RUNNER`.** "Track tests seen red" ran Wordtally's `unittest` discovery on every PR,
  which a project in another language, or with no `tests/`, would fail. `track-red.py` takes
  `--runner`, which CI fills from the repository variable: empty is "not configured" and passes,
  `unittest` checks, anything else exits 2 as a configuration error. Run by hand without it, the
  check is unchanged. The job still runs and reports on every PR. Its self-tests moved to
  "Dashboard metric tests", which runs them whatever the variable says, with their paths among
  its triggers. Seen red: the three new tests failed on the script before the option
  (`unrecognized arguments: --runner`).
  - ```broken: track-red.py treats an empty runner as unittest → AssertionError: 2 != 0 : track-red.py: TRACK_RED_RUNNER `` is not supported; the only runner is unittest```
  - `broken: track-red.py accepts pytest → AssertionError: 0 != 2 : seen red: tests.test_app.T.test_double_a_string (C1.1) on 7d769f1 → FAILED (failures=1); on the head → OK`
- **Tokens with no agent on the page.** The agents chart drew such rows as a bar named
  "unknown", and the implementer's sentence counted them among "the checking agents the rest".
  The bar now reads "agent not recorded", and the sentence gives its share before the rest. Every
  row of jobmatch's saved data has no agent, so its page shows one such bar. Seen red: the new
  page test failed with the bar named `unknown`.
  - `broken: the implementer sentence counts no unknown tokens → AssertionError: False is not true : <b>The implementer</b> (which writes the track code from a brief) used <b>20.0%</b> of the context read (100 of 500) and <b>20.0%</b> of the output (200 of 1k); the main sessions (specs, review, the breaks on purpose, the pull requests) <b>30.0%</b> of the output; the checking agents the rest.`
- **Language limits, in the README:** `track-red.py` discovers `unittest` tests under `tests/`;
  `seen-red.py` copies only changed files under `tests/`; `evidence.py` looks named tests up as
  Python classes under `tests/`. Other languages keep the `seen red:` record by hand. General
  runner adapters are a separate change.

### 78. Instructions and CI match what the kit does (step 4)

- **Ported from Wordtally,** after comparing each retained document with its copy there; the
  kit already had "One session per step", the implementer brief and the re-count rule.
  - The phase-end audits run on fresh `main` after the phase's last closing PR has merged,
    never inside it: CLAUDE.md step 6 and the auditors' table, `docs/workflow.md`, the
    plan-auditor's description and the three end-of-phase auditors' timing lines.
  - The auditors' hook, with its limits: it blocks the git and `gh` commands it recognises as
    writes and, at the auditor's stop, finds what git shows changed; it reads commands, not
    what a program does, so it is not a sandbox.
  - `seen-red.py` in CLAUDE.md "The implementer" and `specs/README.md`, for tests under
    `tests/`, with the stash route for any other layout and the CI opt-in.
  - A pitfall: on a CRLF tree, `git diff --exit-code` under `break.py` reports git's CRLF
    warning; run `git -c core.safecrlf=false diff`.
  - What stayed Wordtally's: its commands, paths, frozen tests, model and Pages URL, and the
    wording the kit has since replaced (the defect-rater's "merged or not", the template's
    Evidence line). The manifest says so row by row.
- **No Wordtally day or PR in the code a copy keeps.** Its PR numbers (#15, #18, #27, #46) left
  `track-red.py`, `seen-red.py`, `auditor-guard.py` and `pr-checks.yml`; its days left
  `evidence.py`'s comments, the relabel panel's sentence on Days 1 and 3 (now: a day whose Notes
  quote no counts is not counted), and the test comments and fixtures that named it.
  `starter-check.py` searches for `wordtally` too; `CLAUDE.md` and `specs/README.md` keep their
  marked evidence from it, exempt as the source project's is. The page-prose test lists the
  removed sentence's words.
  - `broken: the relabel panel's Day 1 and Day 3 sentence put back → AssertionError: Lists differ: ['Day 1 does not', 'Day 3 tells'] != []`
  - `broken: wordtally left out of the starter scan's markers → AssertionError: the probe line not found: []`

    The probe: a scratch clone of the candidate with one commit adding `docs/probe.md`, "Built
    after Wordtally."; `starter-check.py` stopped at "5. failed: 1 lines in 1 files name the
    source project: docs/probe.md", and the break ran a check that `hits()` finds that line.
- **CI.** "Drift and gap move when they should" runs every `scripts/test_*.py` in a loop, each
  in its own log group, all run, the job failing if any did: `test_infra_summary.py` ran nowhere
  before, and a new test file now runs without an edit to the workflow. Its trigger paths are
  every script and the page's HTML, CSS and JS, besides the agents, settings, project file and
  page fixtures. A new job, "Token counts on Windows", runs `test_token_usage.py` on
  `windows-latest`, where the long-path regression bites; on Linux it passes either way. The
  gate needs it and the starter job; in a copy without `kit/` the starter's step is skipped and
  the job passes. Check names are unchanged. The README says each project adds its own test
  workflow and requires its check, and requires "Track tests seen red" once
  `TRACK_RED_RUNNER` is set.
  - `broken: the long-path prefix never added → AssertionError: {'main': 3} != {'main': 3, 'implementer': 7}`

    Run on Windows. The loop, run locally under Git Bash, ran all 12 files and exited 1 on
    `test_spec_drift.py`'s one known failure, the page comparison that step 5 reviews.
  - Missed, mine: the loop's job installed only `numpy`, and `service-wiring.py` imports `yaml`.
    Locally PyYAML was installed, so the miss showed only on the PR's first CI run (7 of 7
    `test_service_wiring.py` tests failed, exit 1). The job now installs `pyyaml` too, as
    `pr-checks.yml`'s wiring job does, and the README names it.

### 79. The page comparison reviewed, and the page at phone width (step 5)

- **Every test file fails when a test does.** Each of the 12 `scripts/test_*.py` ends in
  `unittest.main()`. A temporary copy of each with one failing test added exited 1; the same
  copies with a passing test exited 0.
- **The comparison's baseline holds.** `main`'s `dashboard.js` (and `f66c095`'s) draws the source
  project's saved data to exactly the saved hashes, 54 boxes. Of the 8 boxes that differ, all
  change in `2fa694d`, `token-agents` again in `88b969d`; step 4 (`db92366`) changed none.

  | Box | Change | Why the new version is right |
  |---|---|---|
  | `evidence` | the column reads "Seen red, recorded" | it counts the `broken:` record, not proof that the tests failed (Wordtally `10bee7e`) |
  | `evidence-checks` (new) | "Not checked: no report" | the saved data has no evidence report |
  | `readout` | "Spec names in code, all places"; "Spec names in production" shows "–"; the gap against shuffled counts (95%: 45.3–48.5°); two lines on what the numbers do not measure | the data predates production coverage; the band is the data's own `gap_chance_band` (Wordtally `0ebb970`, `f04a96a`) |
  | `relabel` (new) | every day "not counted: the Notes give no counts" | the data predates the blind relabel |
  | `token-bars`, `token-legend` | 9 `claude-haiku-5-5` rows in Haiku's colour, were grey as "other" | `MODEL_VAR` names that model now; only fills changed (Wordtally `f1a8db6`) |
  | `token-implementer` | empty, was "17.4% … 18.3%" | the old sentence took every Haiku row for the implementer; it now counts by `agent`, and 0 of 135 rows have one, so nothing is guessed (item 76) |
  | `token-agents` (new) | one bar, "agent not recorded 13.00M" | no row records an agent; the bar was "unknown" until item 77 |

  Saved with `kit/compare-page.py --write` in its own commit; then 57 of 57 boxes the same.
- **The page at 375 px.** Drawn in headless Edge at 1280 and 375 px: the empty starter, Wordtally's
  generated data and the source project's saved data. No script error, failed panel, NaN or
  undefined. At 375 px two pages scrolled sideways: the source project's to 420 px, from test ids
  and commands in "Named tests not running on main" (as on `main`), and Wordtally's to 650 px,
  from those, an 82-character temp path in "Failed or could not run", and `#evidence-checks`
  taking its table's width as its minimum. `dashboard.css`: a panel's boxes may shrink
  (`min-width: 0`, as the page's outer boxes already could) and its list items break anywhere.
  Page width at 375 px, Wordtally's and the source project's: 650 and 420 before, 484 and 375 with
  the list rule alone, 375 and 375 with both; the empty starter 375 throughout; 1280 px unchanged.
- **Follow-ups, seen and not fixed here; all three fixed in item 80:**
  - The agents chart's labels shrink with its SVG and are unreadable at 375 px; every chart on the
    page scales this way, this one most.
  - The empty starter's next step reads "Every day is done." with 0 days. It is in
    `spec-drift.py` since the kit's first copy (`5507876`), not new in v2.
  - The empty starter's "Who spent them" is a heading with nothing under it, and its relabel
    table holds only an "All counted" row of dashes; the token panel's empty state above covers
    both, but each could say so itself.

### 80. Item 79's follow-ups: the agents chart at phone width, and the empty starter's words

- **The agents chart is HTML, not an SVG.** Its 11 px labels sat in a 1000-unit `viewBox`, so at
  375 px, with the box 286 px wide, they drew at about 11 × 286 / 1000 ≈ 3 px (worked out, not
  measured). Each agent is now a row of one grid: label, bar (one segment per model, as before),
  number; the labels are 13 px at every width, and under 520 px each sits above its bar. The
  other charts still scale with their SVG; none has labels this long beside its bars.
  - `broken: the agents chart drawn inside a scaled SVG again → AssertionError: '<svg' unexpectedly found in '<svg viewBox="0 0 1000 68"><foreignObject width="1000" height="68"><div class="hbars" role="img" aria-label="Output tokens by agent"><div class="hbar-row" data-i="0"><span class="hbar-label">main sessions</span><span class="hbar-track"><i style="width:100.00%;background:var(--m-opus)"></i></span><span class="hbar-value num">300</span></div><div class="hbar-row" data-i="1"><span class="hbar-label">implementer</span><span class="hbar-track"><i style="width:66.67%;background:var(--m-opus)"></i></span><span class="hbar-value num">200</span></div></div>'`
- **No day specs is not "Every day is done."** With no days, `next_step()` now reads "No day
  specs yet: fill in plan.md, then write the first day's spec (specs/README.md)."; a run whose
  days are all finished still reads "Every day is done.".
  - `broken: the next step with no day specs says every day is done → AssertionError: 'Every day is done.' != "No day specs yet: fill in plan.md, then [41 chars]md)."`
- **The empty starter says what is missing.** With no token counts, "Who spent them" reads "No
  agents to show: there are no token counts to split by agent."; with no finished day, the
  relabel table reads "No finished day yet: a day is counted once its Notes quote
  `relabel.py compare`." in place of an "All counted" row of dashes.
  - `broken: no empty state under Who spent them → AssertionError: None != '<p class="load-error">No agents to show:[45 chars]</p>'`
  - `broken: the relabel table's empty state removed → AssertionError: 'No finished day yet: a day is counted once its Notes quote' not found in ''`
- **Seen red:** the four new tests and the moved label check failed on `main`'s code.
- **The page comparison.** One box changed, `token-agents`: on the source project's saved data,
  the same bar, "agent not recorded 13.00M", with the same five model fills in the same order,
  drawn as HTML; the other 56 boxes byte-identical. Saved with `kit/compare-page.py --write` in
  its own commit; then 57 of 57 boxes the same.
- **At 375 and 1280 px,** in headless Edge: the empty starter, Wordtally's generated data and the
  source project's saved data. Each page is 360 px wide at 375 (the viewport less its scrollbar)
  and 1265 at 1280, so none scrolls sideways; the agents labels are 13 px at both; no script
  error, failed panel, NaN or undefined.
- **Missed, mine:**
  - `--window-size=375,900` in this Edge's `--headless=new` gave a 564 px viewport, and my first
    run read as 375 px. Each page now loads in a 375 px `iframe` and reports `innerWidth` with
    its measurements.
  - Two new tests first read their box as `panels[...]`: on `main`'s code, and under the relabel
    break, the box was never written, and the test errored with a `KeyError` (the first relabel
    break reported "FAILED (errors=1)"), which proves nothing. They read it with `.get` now and
    fail on the value. One break was refused: its `--find` text occurs twice.

### 81. Item 74's checklist, read from the pilot's history

Wordtally ran Days 2-5 after item 74's open bullets were written (its #20, `69c419b`). Each was
checked against its git history, its PRs and CI runs, and its live page's data
(`window.SPEC_DRIFT`), read only. Its main was at `82b4ce7`.

- **The Tokens panel: done.** The live page's `tokens` holds 26 rows (date, day, model, agent,
  counts) for Days 1-5 and replies with no day. `docs/dashboard/token-usage.json` was refreshed
  at each close (Day 4's `1959891`, Day 5's `54302e8`).
- **The day panels: done.** On the live page, all five days are done.
  - "Pull requests per day": Day 1 #1, #4, #5; Day 3 #7-#10; Day 2 #11-#13; Day 4 #14-#16;
    Day 5 #17-#19. The stops' estimate against actual reads 3 → 3 for each day.
  - The gap angle moves over 50 points with 20 distinct values, 64.26 at #1 to 46.08 at #50.
  - The tags: Day 1 9 criteria (7 `new`, 2 `hold`), Day 2 4 (3, 1), Day 3 5 (3, 2), Day 4 4
    (2, 2), Day 5 5 (3, 2); every one ticked, with 8, 3, 3, 2 and 3 evidence tests.
  - Hand-offs: Day 1's Notes give H1.1 to Day 2 and H1.2 to Day 3; Day 3's spec (#7) says
    "H1.2 is picked up here"; Day 2's spec (#11) says "H1.1 and H3.1 are picked up here". The
    kit's `hand_offs()`, run on Wordtally's tree as each merge left it, reads H1.2 → Day 3
    "(picked up)" at #7 and H1.1, H3.1 → Day 2 "(picked up)" at #11. The live page's list is
    empty, as it should be: every day is finished.
- **The order and the stop: done.** `plan.md` reads "1. Phase 0: Days 1, 3. **Stop and
  evaluate.**" and "2. Phase 1: Days 2, 4-5."; the live page has the order [1, 3, 2, 4, 5],
  Day 2 out of order, and `stop_after` 3, as did the data rebuilt at #5 and #7. The stop's
  decisions went into `plan.md`'s Course corrections in #10 (`46b9423`), before Day 2's spec
  in #11.
- **`Oversized:`: fixed in item 83.** It never happened in the pilot, and nothing else had run it.
  - No Wordtally PR went over 400 lines: the largest, #41 and #46, changed 398 each. Day 4's
    track, the one item 74 expected, was #15 at 71 lines: its stopword list is 45 words, and
    its `plan.md` says "One list shows the mechanism".
  - #40 is the only PR that names `Oversized:`, and says why it did not use one: its evidence
    report, 891 lines indented, was rewritten to one check per line (104) before the push.
    Its "Diff stays reviewable" run (40873088727) passed at 127 lines.
  - None of its 254 CI runs failed. The `Oversized:` branch of `pr-checks.yml` (line 123) has
    never run, and no `scripts/test_*.py` covers it.
- **Found, fixed in item 82: a hand-off to a day whose spec is not written yet.** `hand_offs()` in
  `scripts/spec-drift.py` counts a day as ahead only when its spec file exists (`d in text`),
  not when `plan.md` puts it after the current day. A day writes its own spec, so between days
  the panel is wrong:
  - At #5 (Day 1 done, no Day 3 or Day 2 spec), H1.1 and H1.2 both come out with no target, and
    the page draws them under "No later day picks these up", though `plan.md` has Days 3 and 2
    ahead.
  - At #10 (Day 3 done, no Day 2 spec), H1.1 is not on the panel at all, still not picked up:
    Day 3's spec mentions its ID, which counts as a citation, so the "no later day" entry is
    dropped too.
  - Seen by calling the kit's `hand_offs()` with each day's status as it was at #5, #7, #10 and
    #11: a rebuild at an old commit reads GitHub's PRs as they are now, and the Dashboard runs'
    Pages artifacts from then have expired.
- **Checks:** Markdown only, so no test, break or page comparison.

### 82. A hand-off to a day whose spec is not written yet (item 81's bug)

- **A day is ahead once `plan.md` puts it in the order.** `hand_offs()` in
  `scripts/spec-drift.py` counted a day as ahead only when its spec file existed. A day writes
  its own spec, so between days the next day never had one. A day is now ahead when it is in the
  order, not finished and not a placeholder; a day with no spec has nothing to pick an item up,
  so it is listed, not picked up.
- **The test,** on Wordtally's data (order 1, 3, 2, 4, 5; Day 1's Notes give H1.1 to Day 2 and
  H1.2 to Day 3):
  - At its #5 (Day 1 done, no other spec): H1.2 → Day 3 and H1.1 → Day 2, neither picked up.
    Before the fix both had no target, under "No later day picks these up".
  - At its #10 (Day 3 done, its spec citing both IDs, no Day 2 spec): H1.1 → Day 2, not picked
    up. Before the fix it was missing from the list.
  - **Seen red** on `main`'s code: `AssertionError: Lists differ: [[(None, 'H1.1', False), (None, 'H1.2', False)], []] != [[(3, 'H1.2', False), (2, 'H1.1', False)], [(2, 'H1.1', False)]]`.
  - `broken: a day counted ahead only once its spec exists → AssertionError: Lists differ: [[(None, 'H1.1', False), (None, 'H1.2', False)], []] != [[(3, 'H1.2', False), (2, 'H1.1', False)], [(2, 'H1.1', False)]]`
- **The page comparison:** 57 of 57 boxes the same.
- **Missed, mine:**
  - The new test's first fixture had no code file, and `git grep` exited 1 on it: an error,
    not a failure. It now has one, as the other hand-off tests do.
  - The first break named the test in `SpecDriftTest`, where it is not, and reported
    "FAILED (errors=1)". It was rerun on `HandOffTest`.

### 83. The `Oversized:` path, run by a test (item 81's leftover)

- **A test of the workflow's own text.** `scripts/test_diff_limit.py` reads the `run:` block of
  "Enforce the limit, unless an override is documented" from `pr-checks.yml` and runs it in bash
  (Git's own on Windows, found as `evidence.py` finds it), with `CHANGED`, the workflow's
  `MAX_CHANGED_LINES` and `PR_BODY` set. `pr-checks.yml` is unchanged. The step that counts the
  lines needs a pull request and is not run. Five tests:
  - 12 and 400 lines pass, "within the limit of 400".
  - 401 lines and no `Oversized:` line fail with the `::error::` line.
  - 512 lines with "Oversized: <reason>" on a line of a CRLF body pass, with the `::warning::`
    line and no error.
  - 512 lines with an empty "Oversized:" fail: alone, with trailing spaces, and in a CRLF body,
    where the carriage return is not a reason.
  - The limit is 400.
- **`pr-checks.yml` joins the test workflow's `PATHS`,** so a PR that edits the step runs the
  test.
- **Seen red:** none on `main`, where the step is the same text; the breaks show the tests fail.
  - `broken: the Oversized: regex without its \S, so an empty reason counts → AssertionError: 0 != 1 : ::warning::512 changed lines exceeds 400, but an 'Oversized:' reason is documented in the description.`
  - `broken: the Oversized: line never matched → AssertionError: 1 != 0 : ::error::512 changed lines exceeds the limit of 400.`
- **Item 74's last bullet is ticked** on this test, without waiting for a project's PR over 400
  lines.

### 84. Align the starter instructions with the existing controls

- **The bounded cleanup from [the assessment](ASSESSMENT.md), step 1.** Its concrete gaps
  showed a template without the runner's required field, conflicting track order, omitted
  replay instructions and controls that could pass without checking project behavior.
  The assessment ships with this PR; no later assessment step is started.
- **The template names its test and owning tracks.** `specs/_template.md` now has a `Test:`
  field and criterion IDs in the Work cells. `specs/README.md` explains the parser's format
  and requires sequential tracks from fresh `main`, matching `CLAUDE.md`. Other mentions of
  parallel tracks are historical defect records, preserved as such.
- **Closing instructions require a manifest and post-merge replay.** `CLAUDE.md` and
  `specs/README.md` give the real CLI and distinguish missing, stale and failed evidence.
  Replay needs a merged closing commit and blocks advancement manually; it is not a supplied
  CI gate. README setup lists default, configured and manual controls explicitly.
- **Seen red:** the new template parsing/ownership test failed against the unchanged template
  on `main`: "AssertionError: Tuples differ: ('new', []) != ('new', ['ExampleTest.test_new_behavior'])".
  It passes with the example filled in; the deliberate break also failed and was restored:
  - broken: the template Test: field removed → AssertionError: Tuples differ: ('new', []) != ('new', ['ExampleTest.test_new_behavior'])
- **Deferred follow-ups:** **Evidence replay CI gate** (respect the post-merge requirement)
  and **Closing criterion wording check** (compare with the accepted pre-track spec).
  **Dashboard changes** and **Broader refactoring** are also named follow-ups, outside this PR.

### 85. Replay a closed day's evidence in CI before advancement

- **Item 84's evidence gate follow-up,** addressing the assessment's evidence tooling row.
  `closing_spec()` in `scripts/evidence.py` reuses the closing-branch pattern from
  `close_commit()`: an actual merge returns its one day spec, an ordinary merge or direct
  commit returns no spec, and a closing merge with zero or two specs fails naming the day.
  The lookup reads the spec paths at the given commit; replay behavior and reports are unchanged.
- **The Evidence replay workflow** runs on pushes to `main`, with full history and Python.
  `scripts/close-evidence.py` skips only a non-closing merge, otherwise calls the existing
  replay CLI, preserving each marked check and its exit status. The JSON report is uploaded
  even when replay fails. Manual dispatch optionally selects a previously closed day.
- **Advancement checks the run for the merge SHA.** `CLAUDE.md` and `specs/README.md` give
  the run-list and run-view commands, require completed success, and keep the local replay
  command. README lists replay as active by default. This is post-merge: it cannot block its
  own merge and is not a required status check.
- **Five throwaway-repository tests, each broken at its assertion:**
  - broken: the closing spec lookup always skips a matching spec → AssertionError: None != 'specs/day-07-example.md'
  - broken: an ordinary merge treated as a close → AssertionError: 'unexpected spec' is not None
  - broken: a direct commit treated as a close → AssertionError: 'unexpected spec' is not None
  - broken: a closing merge with no spec skipped → AssertionError: ValueError not raised
  - broken: a closing merge with two specs skipped → AssertionError: ValueError not raised
  The workflow YAML cannot be unit-tested here. Its command run locally on fresh `main`'s
  HEAD printed "not a closing merge". Four initial mutation commands were misquoted by
  PowerShell before the checks ran; rerunning with argument lists produced the assertions above.
- **Still deferred:** pre-merge replay with candidate/base revisions; the closing criterion
  wording check against the accepted pre-track spec; dashboard changes; making the gate a
  required status check (a post-merge run cannot be one); broader refactoring.

### 86. Keep accepted criterion wording outside spec-change PRs

- **Item 85's deferred closing criterion wording check,** addressing the assessment row
  "Closing criteria can be reworded". `scripts/criteria-wording.py` compares changed day specs
  at the merge base and head by ID, tag and whitespace-normalised statement, including
  "Red today:" and `Test:`. It reuses `track-red.py`'s `CRITERION`, `section`, `criteria` and
  unreadable-criteria diagnostics; nothing moved and track-red behavior is unchanged.
  Ticks and appended evidence/break records pass. Added/deleted specs are reported separately
  and fail. Changes outside Acceptance criteria are ignored.
- **Criteria keep their wording** runs on every PR with full history and the merge base;
  only `day-NN/spec-<slug>` branches are exempt, including no tooling override. README lists
  it as active by default and the spec rules explain it; `CLAUDE.md` needed no extra clause.
  It rejects any rewording, cannot judge meaning or whether a change is substantive, and
  trusts spec-change PRs to the maintainer's review.
- **Twelve tests; eight deliberate breaks failed at assertions.** `break.py` was invoked
  with Python subprocess argument lists, naming each exact test, avoiding shell quoting:
  - broken: statement comparison disabled → AssertionError: Lists differ: [] != ['C07.1: statement changed']
  - broken: Red today comparison disabled → AssertionError: Lists differ: [] != ['C07.1: statement changed']
  - broken: Test field comparison disabled → AssertionError: Lists differ: [] != ['C07.1: statement changed']
  - broken: tag comparison disabled → AssertionError: Lists differ: [] != ['C07.1: tag changed']
  - broken: removed criterion ignored → AssertionError: Lists differ: [] != ['C07.2: removed']
  - broken: added criterion ignored → AssertionError: Lists differ: [] != ['C07.3: added']
  - broken: closing rewording allowed to pass → AssertionError: 0 != 1 : specs/day-07-example.md: C07.1: statement changed
  - broken: added and deleted specs allowed to pass → AssertionError: 0 != 1 : specs/day-07-example.md: spec deleted
  The workflow job cannot be unit-tested here. Its command run locally on this branch against
  `main` printed "no day spec was touched" and "0 criterion/spec differences".
- **Still deferred:** judging whether rewording is substantive; checking `plan.md`;
  pre-merge evidence replay with candidate/base revisions; dashboard changes.

### 87. Define the replay format and tally human judgments

- **Assessment recommendation 2's replay format, without cases.** The embryonic-benchmark
  paragraph identifies an unstated partial-credit rule behind "approximately 20/27" and no
  precision estimate. The README defines kinds, splits, severity, verification and run records;
  the empty versioned manifest, checker and scorer fix the format before the baseline.
- **Full and partial remain separate,** with strict and lenient recall, missed blocking,
  false alarms and precision. Held-out keys stay outside this public repository and are
  pinned by sha256 of file bytes; unverified keys cannot be scored. Valid findings outside
  the key stay apart from false alarms. Matching output to the key remains a person's
  judgment: the scorer only tallies it, without authenticating saved auditor output.
- **Fifteen temporary-file tests; fourteen assertion failures under deliberate breaks.**
  Python subprocess argument lists named each exact test when invoking `break.py`:
  - broken: partial counted as full → AssertionError: 0 != 2 : dev: full=2 partial=0 missed=1
  - broken: sha256 comparison skipped → AssertionError: 0 != 1 : held: full=1 partial=1 missed=1
  - broken: unverified case allowed → AssertionError: 0 != 1 : dev: full=1 partial=1 missed=1
  - broken: valid outside key counted as false alarm → AssertionError: 0 != 2 : dev: full=1 partial=1 missed=1
  - broken: duplicate case ID allowed → AssertionError: 0 != 1 : 2 cases
  - broken: bad kind allowed → AssertionError: 0 != 1 : 1 cases
  - broken: bad split allowed → AssertionError: 0 != 1 : 1 cases
  - broken: short commit allowed → AssertionError: 0 != 1 : 1 cases
  - broken: missing development key ignored → AssertionError: 0 != 1 : 1 cases
  - broken: held-out path allowed → AssertionError: 0 != 1 : 1 cases
  - broken: unjudged finding allowed → AssertionError: 0 != 1 : dev: full=1 partial=1 missed=0
  - broken: unknown finding allowed → AssertionError: 0 != 1 : dev: full=2 partial=1 missed=1
  - broken: invalid key severity allowed → AssertionError: 0 != 1 : 1 cases
  - broken: clean false alarm ignored → AssertionError: 'false alarms=0 precision=n/a' != 'false alarms=1 precision=0.000000'
  The first mutation runner could not print its arrow in cp1252; UTF-8 fixed the runner.
- **Still deferred:** the 12–20 cases (including clean, broken-check and cross-day cases);
  maintainer key verification; baseline run and results table; automating auditor runs or
  snapshot export; automatic model matching; workflow comparison; dashboard changes.

### 88. Commit eight development replay cases and their answer keys

- **Assessment recommendation 2's first cases:** three historical-defect cases (Days 21,
  24, 27), two broken-check cases (15, 38), one cross-day case (28), and two clean cases
  (10, 16). The four earlier replay days now have written keys instead of an unstated count.
  The 29 findings come only from real spec-change PR diffs and descriptions, never replay
  output. Each has a severity and full/partial rubric; clean keys are empty.
- **Snapshots:** first parents of the fix PR merges, except clean cases at the fix merge.
  All eight commits and spec paths exist in the local jobmatch clone. Clean candidates require
  no later criteria correction or recorded spec defect; Days 10 and 16 have only closing
  ticks/evidence and Notes afterwards. Their origins state the reviewed history horizon.
- **Every key is unverified:** all verification fields are null until the maintainer checks
  the cited PRs and records themselves. No auditor, export or scoring run was performed.
- **One committed-manifest test, with the exact test named in the mutation command:**
  broken: committed snapshot commit shortened → AssertionError: 1 != 0 : dev-day21-harness-routing: invalid source/commit
  The deliberate break failed in the status assertion, not setup; the manifest was restored.
- **Still deferred:** held-out cases and their private keys (next PR); maintainer key
  verification; baseline run and results table; automating auditor runs or snapshot export;
  changes to replay-set.py, its README rules or the spec-auditor; workflow comparison;
  dashboard changes.

### 89. Pin eight held-out replay cases with private answer keys

- **Assessment recommendation 2's held-out cases:** two historical-defect cases (Days 7,
  14), two broken-check cases (8, 25), two cross-day cases (18, 19), and two clean cases
  (3, 6). Keys and separate provenance files live in
  `../agentic-workflow-kit-replay-keys/`; only each key's file-byte sha256 is committed.
  A key committed to this public repository would not be held out.
- **Chosen by item 88's rules:** defect snapshots are first parents of their fixing merges;
  clean snapshots are spec-change merges with no later criteria correction or recorded spec
  defect. Reviewed PR changes, subsequent spec history and the defect records; findings come
  only from PR changes, never auditor output. Days 10, 15, 16, 21, 24, 27, 28 and 38 were
  excluded, and each added day appears once. Public origins are opaque; actual provenance and
  clean-bar evidence are beside the private keys. Snapshots and spec paths exist in jobmatch:

| Case | Kind | Day | Snapshot commit |
|---|---|---|---|
| held-day03 | clean | 3 | `e5bcbc26fe236148c4e2892181daae4a17bce628` |
| held-day06 | clean | 6 | `7b427186baf53b5ae6c8b545692e75e808abe859` |
| held-day07 | historical-defect | 7 | `c72496e0e25b7243442e7f5862117b3b06b53943` |
| held-day08 | broken-check | 8 | `c8a291fd678dad15743a7b9e077b588ff6b0f969` |
| held-day14 | historical-defect | 14 | `bcb860eebacddc11e5332b2dbbf1b1319d62831f` |
| held-day18 | cross-day | 18 | `c641439bc70e6e9568430ac1e72079e8c073a013` |
| held-day19 | cross-day | 19 | `54283b8d139d86327f48f4f2e6a093cc036d730c` |
| held-day25 | broken-check | 25 | `e4be87e009652f21e0746fa28b905ed28199f10d` |

- **Every key remains unverified** until the maintainer verifies it, including the development
  keys. The maintainer must keep a backup of `../agentic-workflow-kit-replay-keys/`:
  this repository cannot restore a lost key. Every private key matches its fingerprint and
  parses; no auditor, snapshot export, scoring or baseline run was performed.
- **Existing committed-manifest assertions updated; no test added.** The baseline and final
  suites each ran 317 tests. The exact test was
  `scripts.test_replay_set.ReplayTest.test_committed_manifest`; the mutation failed in its
  status assertion, not setup, and the manifest was restored:

  > broken: held-out sha256 shortened → AssertionError: 1 != 0 : held-day07: held-out key requires only sha256

  The first mutation attempt selected the shared clean-key hash; the runner refused the
  nonunique replacement without changing the file. Repeated with a unique hash, under UTF-8,
  the recorded line contains the U+2192 arrow.
- **Still deferred:** maintainer key verification (development and held-out); backing up the
  private keys (the maintainer's); baseline run and its results table; automating the auditor
  run or the snapshot export; any change to `replay-set.py`, its README rules or the
  spec-auditor; workflow comparison; dashboard changes.

### 90. Record a reduced replay baseline: 7 of 16 cases, judged by an agent

- **Assessment recommendation 2's baseline run.** The spec-auditor was run once on each of 7
  cases. The brief was jobmatch's own at `7cbae28920b08953f63a8c05ff549dcd89b7a910`, sha256
  `506dc155c89a746d5a9994d6a216e4a83b897fa9d37d0db5cae41bafc2524db6`, and the kit commit was
  `6cc16edf1a7d8d9d38453d4ace27e18e7e0fabde`. Each case was exported history-free, the prompt
  was only "Audit Day N.", and the case was not re-run. The auditor took 38.9 minutes and
  6,004,251 tokens in all; without cache reads, 586,430. The scores and the per-case costs are
  in [results](replay/results.md). Outputs, the judging sheet and the run JSON stay outside the
  repository.
- **Key verification, recorded on this branch:** "Codex trace check, accepted by Yusup
  Rozimemet", 2026-10-30, with no key edits. The agent that wrote the keys also checked them.
  No person independently re-derived any key.
- **Reduced scope, by the maintainer:**
  - Development: the first three development cases were run.
  - Held-out: the first held-out case of each kind, in manifest order. This rule was fixed
    before any held-out output existed.
  - dev-day28-review-ownership was interrupted by the maintainer and not re-run.
  - The other eight cases were cut for time and token cost.
  - With one case per kind, each result is an example, not a rate.
- **Judged by an agent, not a person.** The implementing agent hit its rate limit, so the
  maintainer asked the reviewing agent to judge.
  - That agent had seen the development keys before, but not the held-out keys.
  - It read each output in full before reading its key.
  - Where an output met only part of a full rubric, it chose the stricter reading.
  - Its review minutes are an agent's, and must not be compared with a person's.
- **The held-out cases are held out only from this run.** Each snapshot SHA leads to its fix PR
  through public history. Held-out scores are published only as a total over the four cases.
- **No code or tests changed,** so there was nothing to break on purpose. The scorer accepted
  the run JSON and refused nothing.
- **The comparison must re-run the same 7 cases,** with the same scoring. If it uses more of the
  set, it first runs the 9 cases left out here, at this baseline's revision.
- **Still deferred:**
  - the 9 cases not run;
  - judging by a person, or by a second rater;
  - proposing the valid findings outside the keys as verified key edits;
  - automating the auditor run or the snapshot export;
  - the workflow comparison;
  - keep-or-simplify;
  - dashboard changes.

### 91. Defer the workflow comparison and keep-or-simplify for token cost

- **Assessment recommendations 3, 4 and 5 are not run,** by the maintainer's decision: the
  maintainer cannot afford their token cost. The kit stays as it is, and no component is kept
  or cut on evidence it does not have.
- **Why the cost is too high.** The reduced baseline (item 90) ran only the auditor, once on
  each of 7 cases, and cost 6,004,251 tokens; 586,430 without cache reads. Recommendation 3
  asks for six full implementation runs: three tasks, each once with the kit and once without.
  A run with the kit includes at least one auditor run, the implementation, and the review and
  closing steps, so this estimate puts the comparison at several times the baseline's cost,
  before any human review time. This is an estimate, not a measurement.
- **What can be said without it.** The replay baseline measures the auditor's detection on 7
  cases, one example per kind; it is not evidence about the whole workflow's value. The
  assessment's question, whether the kit's ceremony earns its cost on unseen tasks, stays open.
- **A cheaper route, if one is wanted later:** one task instead of three, run once per
  condition, with the budget, acceptance checks and assistance rule written down before either
  run. It gives one paired example, not an estimate.
- **No code or tests changed,** so there was nothing to break on purpose.
- **Still deferred:** the workflow comparison, keep-or-simplify, comparing another model, and
  everything item 90 left deferred.

### 92. Index the criteria that still describe the system

- **The OpenSpec comparison found a living-system-model gap:** the kit records what each day
  promised, but has no generated view of which promised behaviours still hold. Add
  `scripts/behaviour-index.py`, which reuses `spec-drift.py`'s criterion parser and lists the
  ticked criteria not replaced by a later day. The index is generated from the day specs each
  time; it is not a hand-written record that can drift.
- **A behaviour change names what it replaces.** The `Replaces:` rule is in the spec rules and
  template, and both auditors compare the current day or phase with the generated index.
- **The spec-auditor's brief changed,** so the held-out replay result in
  [kit/replay/results.md](replay/results.md) is for the brief before this item, not this one.
- **Not adopted:** the agreement gate already exists in the spec-change PR and CI's "Criteria
  keep their wording"; OpenSpec's change folders would add a second format; a lighter mode is
  deferred until the cost of a day is measured.
- **Written by Codex from a brief, reviewed in the main session,** which found four faults and
  fixed them with a test each, all three tests seen red on Codex's version: a `Replaces:` line
  was paired with its criterion by position, so a list link above the first criterion moved it
  onto the wrong one (each block is now parsed on its own); a `Replaces:` line without
  `— was:` was ignored without a word (now a problem); files were ordered as strings, so Day 100
  was listed before Day 99; and the new lines in the briefs and the rules were not wrapped.
- **Breaks on purpose:**
  - `broken: unticked Replaces lines retire earlier criteria → AssertionError: '1 criteria in force, 0 replaced, 1 unticked' not found in '0 criteria in force, 1 replaced, 1 unticked\n\n| Day | ID | Tag | Claim | Tests | Spec file |\n|---:|---|---|---|---|---|\n'`
  - `broken: same or later day replacement is accepted → AssertionError: 0 != 1`
  - `broken: a Replaces: line without — was: is accepted → AssertionError: 0 != 1`

### 93. Run the replay-set tests in CI

- **`scripts/test_replay_set.py` had no `unittest.main()` guard,** so CI's loop, which runs
  `python "$t"` for each `scripts/test_*.py`, ran none of its 16 tests and passed. Found in the
  review of item 92. With the guard it reports "Ran 16 tests" and OK; the other 16 test scripts
  already had it.
- **Break on purpose:**
  - `broken: replay test entry-point guard removed → no output`

### 94. Fail CI on an invalid Replaces: line

- **CI runs the behaviour index** and its tests on every PR, so invalid `Replaces:` lines fail
  before a spec merges.
- **The first push ran without numpy,** so its own PR job failed all 14 tests with
  `ModuleNotFoundError`; the local run passed because numpy was installed there.
- **Breaks on purpose:**
  - `broken: a Replaces: line without — was: → - day-02-next.md C02.1: Replaces: C01.1 missing`

### 95. Try a one-PR short spec

**Verdict (2026-10-31): change and keep the mode.** The three Wordtally pilots were
[#54 `--version`](https://github.com/Yusuprozimemet/wordtally/pull/54) (token count not
recorded), [#55 `--pretty`](https://github.com/Yusuprozimemet/wordtally/pull/55) (37,105
Codex /status tokens), and [#56 `--min-frequency`](https://github.com/Yusuprozimemet/wordtally/pull/56)
(38,735 Codex /status tokens). Each combined spec, tests and code: respectively 26, 44 and
54 changed lines, with one, one and two commits. GitHub records no formal reviews or PR
comments on these; the review that caught #56's encoding loss is not a GitHub review round.
It found em dashes and an arrow saved as `?` before merge; a second commit fixed them. No
post-merge defects are known so far: on Wordtally main at e1d15e9, all 34 application tests
passed and the three options worked in manual checks. This is a small sample, not proof that
escapes cannot occur; the stated drop condition has not occurred.

For comparison, the Day 1-5 track PRs #4, #12, #8, #15 and #18 changed 98, 46, 65, 71
and 63 lines; each had one commit and no formal GitHub review or PR comments. Each day also
had a separate spec-change PR and close, plus spec auditing and blind defect rating; the
end-of-project audits were recorded in #21. The transcript dashboard groups usage by day and
agent, not by track PR: summing input, cache writes, cache reads and output across agents gives
8,430,417, 4,055,205, 3,416,634, 3,466,954 and 2,135,686 tokens for Days 1-5 respectively,
including ceremony. Codex /status and Claude Code transcript counts are different counters,
so they are not like for like; neither these day totals nor the pilot numbers establish a
per-track saving.

Rule change: before opening a short-spec PR, read the saved spec as UTF-8 and inspect its
punctuation, including any `?` where a dash or arrow was intended. UTF-8 validity alone cannot
catch characters already replaced by valid ASCII `?`; an automated check for intended dashes
would need to infer meaning and could reject legitimate questions. Propose such a check only
if a reliable, small rule can be defined; use the explicit review step now.


- Small out-of-day behaviour changes can use a short spec and code in one `change/` PR;
  the red check reads that spec on the head and checks each new test against the base code.
  Day criteria, replacements, contract tests and frozen files remain outside this mode.
- A short spec must contain a new criterion. Ticked short-spec criteria enter the behaviour
  index, and a later day may replace them; a short spec cannot itself declare a replacement.
- After the first three short-spec PRs in a pilot, compare tokens per change and defects found
  after merge with that pilot's track PRs. Drop the mode if a short-spec change has an escape
  that a day's spec-auditor or close would have caught.

### 96. Check the unbroken baseline before recording a break

- [#47](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/47) changed
  `scripts/break.py`, `scripts/test_break.py`, `scripts/test_evidence.py` and `CLAUDE.md`.
  A failing baseline or a regex that never matched could produce a misleading break record;
  the check now runs unbroken first, with the lock held across both runs, and refuses failure.
- **Break on purpose:** No separate break was recorded; the new tests were run against main's
  original `break.py` by stashing that file.
  - ``seen red: the two new baseline refusal tests on main -> `AssertionError: 0 == 0`; the baseline lock test -> `AssertionError: False is not true` (no baseline ran).``
- The focused suite passed 18 tests and the full suite passed 343 tests.

### 97. List the wording check in branch protection

- [#48](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/48) changed `README.md`:
  its required-check prose and JSON example omitted "Criteria keep their wording", despite
  describing it as active by default. Both lists now include it.
- **Break on purpose:**
  - `broken: none → docs only`
- The baseline suite passed 343 tests; the README link check found 0 of 15 links broken.

### 98. Find squash-merged closes in evidence replay

- [#49](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/49) changed
  `scripts/evidence.py`, `scripts/test_close_evidence.py`, `.github/workflows/evidence.yml`
  and `CLAUDE.md`. Replay previously missed squash-merged closes; it now matches closing
  subjects and parent counts in first-parent history, including configured tracker keys, while
  retaining merge-commit lookup. The workflow passes `JIRA_KEY` to replay.
- **Breaks on purpose:**
  - `seen red: test_squash_spec, test_tracker_key_squash → None instead of the spec; test_squash_close_commit, test_latest_close_wins → None instead of the commit SHA`
  - `broken: squash close subject changed → AssertionError: None != 'specs/day-01-example.md'`
- The full suite passed 350 tests; three rejection tests already passed on main.

### 99. Read squash-merged PRs in dashboard history

- [#50](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/50) changed
  `scripts/spec-drift.py`, `scripts/test_spec_drift.py` and `scripts/close-evidence.py`.
  Dashboard history missed PR metadata for squash commits; single-parent commits ending in a
  PR number now use metadata only for a merged PR. Closing-evidence messages say "closing
  commit". Merge commits retain the existing path.
- **Breaks on purpose:**
  - ``seen red: test_a_squash_commit_reads_the_merged_pr_like_a_merge → main returned `(None, "Day 01 track A: thing (#5)", "")` instead of PR 5 metadata. The missing/unmerged PR and two-parent guard tests passed on main. Tests were written and run before implementation, so no stash was needed.``
  - `broken: squash commits excluded → AssertionError: Tuples differ: (None, 'Day 01 track A: thing (#5)', '') != (5, 'Day 01 track A: thing', 'day-01/track-a-thing')`
- The full suite passed 353 tests. The optional scratch dashboard replay was skipped; all
  commits on main so far follow the existing merge-commit path. The two evidence arrows above
  restore intended punctuation where the PR body contains literal `?` characters.

### 100. Say which README controls are procedural

- [#52](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/52) changed `README.md`.
  The README claimed enforcement beyond what `CLAUDE.md` describes for evidence replay,
  the auditor guard and the diff limit; it now states their limits and names the procedural controls.
- **Break on purpose:**
  - `broken: none → docs only`

### 101. Refresh the architecture controls

- [#53](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/53) changed `docs/architecture.md`.
  The old text omitted the passing baseline and squash-merge support, and implied that the evidence gate and every pictured CI job were enforced automatically. It now says what is automatic.
- **Break on purpose:**
  - `broken: none → documentation only`

### 102. Add AGENTS.md, a style check slot and more test runners

- [#54](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/54) changed `AGENTS.md` (new), `CLAUDE.md`, `README.md`, `.github/workflows/pr-checks.yml`, `scripts/break.py`, `scripts/spec-drift.py`, `scripts/track-red.py` and their tests.
  It adds cross-agent instructions, an optional check-only style job, three test runners, and recognition of JavaScript test summaries and skip markers. A configurable check leaves each copied project's tool choices to its maintainers; a runner's summary must show tests ran and failed on the base and passed on the head.
- **Breaks on purpose:**
  - `seen red: RunnerTest.test_more_runner_commands_and_results → AttributeError: module 'track_red' has no attribute 'runner_command' on main.`
  - `seen red: SummaryTest.test_javascript_summaries_precede_failure_details → AssertionError: '1 failed, 4 passed, 5 total' != 'Tests: 1 failed, 4 passed, 5 total' on main.`
  - `seen red: EvidenceTest.test_javascript_skip_markers_and_near_misses → AssertionError: unexpectedly None : it.skip( on main.`
  - `broken: xit skip recognition removed → AssertionError: unexpectedly None : xit(`

### 103. Tidy the documentation style instruction

- [#55](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/55) changed `CLAUDE.md` and `README.md`: wording and whitespace only, with the guidance unchanged.
- **Break on purpose:**
  - `broken: none → documentation-only wording and whitespace change`

### 104. One evidence row per criterion

- [#56](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/56) changed `scripts/spec-drift.py`, `scripts/behaviour-index.py` and `scripts/test_spec_drift.py`.
  `spec-drift.py` now computes a `criteria_index` with one row per criterion: ID, day, phase, tag, claim, spec, track, PRs, tests, citation and test-found states, seen-red evidence, replay state, and replacement links. Attention items come in severity order. Unknown evidence stays null. Only Python computes these; the page follows in a later PR.
- **Breaks on purpose:**
  - `seen red: CriterionIndexTest and EvidenceReportTest → AttributeError: module 'spec_drift' has no attribute 'criterion_index'; KeyError: 'checks' (5 tests, 2 errors)`
  - `broken: unknown cited becomes false → AssertionError: False is not None`

### 105. Needs-attention panel, evidence matrix and inspector

- [#57](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/57) changed `docs/dashboard/dashboard.css`, `dashboard.js`, `index.html`, `kit/page/jobmatch-boxes.sha256` and `scripts/test_spec_drift.py`.
  The dashboard gains a needs-attention panel, a criterion evidence matrix and an inspector for criteria and days. It shows the order and statuses that `criteria_index` supplies, without recomputing them. A null is shown as an en dash. The spec is shown as text: Pages publishes only `index.html`, so a relative link would be dead.
- **Breaks on purpose:**
  - `seen red: python -m unittest test_spec_drift.CriterionPanelsTest → Ran 2 tests; FAILED (errors=2)`
  - `broken: null rendered as no → AssertionError: '<td><span title="not measured">–</span></td>' not found in '<thead><tr><th>Criterion</th>…`

### 106. Split "Other" merges by branch prefix

- [#58](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/58) changed `docs/dashboard/dashboard.js`, `index.html`, `scripts/spec-drift.py` and `scripts/test_spec_drift.py`.
  In the "Pull requests per day" total bar and its legend, "Other" is split into one part per branch prefix, each with its count. `other_group(branch)` makes the split in Python; the per-day chart is unchanged. GitHub Copilot wrote it from a prompt and could not run commands, so the main session ran the checks, the seen-red and the break.
- **Breaks on purpose:**
  - `seen red: OtherGroupsTest → FAILED (failures=1, errors=2)`
  - `broken: drawPerDay ignores DATA.other_groups → AssertionError: 'tooling · 3' not found in '<span><i class="dot" style="background:var(--spec)"></i>Spec change · 0</span>…`

### 107. Let the auditor hook pass outside Claude Code

- [#59](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/59) changed `.claude/settings.json`, `CLAUDE.md`, `scripts/auditor-guard.py` and `scripts/test_auditor_guard.py`.
  The hooks in `.claude/settings.json` now pass when they are not run under Claude Code. VS Code Copilot reads the same file and had every tool call denied (seen in #58). Under Claude Code the auditor block works as before. Copilot ignores the `Bash` matcher and sets no `CLAUDE_PROJECT_DIR`, so the guard never ran there.
- **Breaks on purpose:**
  - `seen red: python scripts/test_auditor_guard.py, with main's .claude/settings.json (stashed) → test_the_hooks_pass_outside_claude_code failed with AssertionError: 2 != 0 for both PreToolUse and SubagentStop.`
  - `broken: the PreToolUse hook exits 2 when CLAUDE_PROJECT_DIR is unset → AssertionError: 2 != 0`

### 108. Simulate shorter sessions and capped tool output

- [#60](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/60) changed `scripts/token-usage.py`, `scripts/test_token_usage.py` and `CLAUDE.md`.
  `token-usage.py --simulate` replays this repository's main-session transcripts. It prints the share of context tokens read that two levers would have saved: a fresh session whenever the context passes 100k, 200k or 300k, and each tool result capped at 2k or 5k tokens. It writes nothing. CLAUDE.md's "One session per step" names it.
- **Breaks on purpose:**
  - `seen red: python scripts/test_token_usage.py on main's code → FAILED (errors=4): the four SimulateTest tests, since simulate does not exist.`
  - `broken: a fresh session restarts from nothing, not the segment's first context → AssertionError: {100000: 300000, 200000: 250000, 300000: 0} != {100000: 300000, 200000: 200000, 300000: 0}`
  - `broken: a capped tool result saves on its own reply only → AssertionError: {2000: 8000, 5000: 5000} != {2000: 16000, 5000: 10000}`
  - `broken: no compaction splits a session → AssertionError: 10000 != 220000`

### 109. Cut long Bash output to its head and tail

- [#61](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/61) changed `scripts/cap-output.py` (new), `scripts/test_cap_output.py`, `.claude/settings.json`, `CLAUDE.md` and `.gitignore`.
  A PostToolUse hook for Bash, `scripts/cap-output.py`, cuts stdout over 8,000 characters to its first and last 3,000, with one line between them giving the count and the path of the full output. The full stdout is saved first, to `.claude/tool-output/`, which `.gitignore` now lists. Every later reply re-reads a long Bash result, so this is the cost it limits.
- **Break on purpose:**
  - `broken: the 8,000-character limit removed, so every result is cut → AssertionError: {'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'updatedToolOutput': …`

### 110. Leave Bash output Claude Code already saved

- [#62](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/62) changed `scripts/cap-output.py`, `scripts/test_cap_output.py` and `CLAUDE.md`.
  Bash stdout of 30,000 characters or more now passes unchanged. That is Claude Code's own limit, `BASH_MAX_OUTPUT_LENGTH`, read when set, and it already saves the full output. The hook acts only between 8,000 and 30,000 characters. Two tests: output at 30,000 is passed and nothing is saved; output at 29,999 is still cut.
- **Break on purpose:**
  - `broken: the default ceiling raised to 300,000 → AssertionError: False is not true : cut output Claude Code had already saved`

### 111. Say that Bash merges stderr into stdout

- [#63](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/63) changed `CLAUDE.md`, `scripts/cap-output.py` and `scripts/test_cap_output.py`.
  Documentation and tests for a case the hook already handled. Claude Code's Bash merges stderr into stdout, so a failing command arrives with `stderr: ''` and its error at the end of stdout. The hook cuts that like any other output, and the last 3,000 characters keep the error. The suite has 15 tests, 13 before this change.
- **Break on purpose:**
  - `broken: hook leaves output whole when its tail holds "Error" (merged stderr) → AssertionError: unexpectedly None : the merged error passed the stderr guard whole`

### 112. Refuse a whole-file Read of a file over 8,000 bytes

- [#64](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/64) changed `scripts/read-guard.py` (new), `scripts/test_read_guard.py`, `.claude/settings.json` and `CLAUDE.md`.
  A PreToolUse hook on Read, `scripts/read-guard.py`, refuses a Read with no `offset`, `limit` or `pages` of a file over 8,000 bytes. The refusal names the file's size and line count and says how to go on: find the part with `grep -n`, or pass the `limit` it names. CLAUDE.md had asked for partial reads since the kit's first commit; before the hook, 16 whole-file Reads of files over 8,000 characters put 164k characters into the main sessions, each re-read by every later reply.
- **Breaks on purpose:**
  - `broken: the size check lets files up to 80,000 bytes through → AssertionError: unexpectedly None : a whole read of 20,800 bytes passed`
  - `broken: offset and limit no longer count as a ranged read → AssertionError: 'read-guard: <tmp>\\big.md is 20,800 bytes, 400 lines. Read the part you need: find it with grep -n, then Read with offset and limit. To read all of it, give limit=401.' is not None : {'offset': 10}`

### 113. Count cut Bash results and large-file Reads, add --since

- [#65](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/65) changed `scripts/token-usage.py` and `scripts/test_token_usage.py`.
  `--tools` prints how many Bash results `cap-output.py` cut, found by the marker at position 3,000 of the result text, and how many Reads of a file over 8,000 bytes were whole or ranged. `--since DATE` restricts `--simulate` and `--tools` to the transcripts whose first timestamp is at or after that date.
- **Breaks on purpose:**
  - `broken: the cut marker checked one character past CUT_AT → AssertionError: Tuples differ: (2, 0) != (2, 1)`
  - `broken: the Read size threshold doubled to 16,000 bytes → AssertionError: Tuples differ: (0, 0) != (2, 1)`
  - `broken: the --since check let every session through → AssertionError: 2 != 1`

### 114. Made-up dashboard data for sample-shop

- [#66](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/66) changed `scripts/demo-data.py` (new) and `scripts/test_demo_data.py`.
  Made-up data in the shape `spec-drift.py` writes for `window.SPEC_DRIFT`, and a test that draws every panel on it. The data is written out by hand, so the same call gives the same dict and reads no date from the clock. Nothing reads it yet; #67 wires it in.
- **Break on purpose:**
  - `broken: demo() drops the rows key the dashboard reads → AssertionError: "Cannot read properties of undefined (reading 'length')" is not None : a panel threw on the demo`

### 115. Build the dashboard from example data when there are no day specs

- [#67](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/67) changed `scripts/spec-drift.py`, `scripts/demo-data.py`, `scripts/test_demo_data.py`, `scripts/test_spec_drift.py`, `docs/dashboard/dashboard.css`, `dashboard.js`, `index.html`, `kit/page/jobmatch-boxes.sha256` and `CLAUDE.md`.
  `spec-drift.py --build` shows example data when the repository has no day specs yet, with a banner under the header. The real data returns once the first day spec merges, and `--out` still writes only real data. `page_data(real, spec_days)` makes the choice, so the tests can check it without git or gh. `--build` was not run end to end, because it reads GitHub through `gh`; the decision and the banner are covered by tests.
- **Breaks on purpose:**
  - `seen red: python scripts/test_demo_data.py on main's code → FAILED (errors=4): two AttributeError (no page_data), two TypeError (no #demo-banner).`
  - `broken: page_data returns the real data even with no day specs → AssertionError: None is not True`
  - `broken: the banner is hidden even on the demo data → AssertionError: True is not false`

### 116. Fill the demo dashboard's empty charts

- [#68](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/68) changed `scripts/demo-data.py` and `scripts/test_demo_data.py`.
  The example data now fills the two charts that drew only their axes: "The sawtooth, up close" (coverage) and "Merge by merge" (evidence history). A new test draws the demo and fails on any chart box that draws no data line.
- **Breaks on purpose:**
  - `seen red: DemoData.test_every_chart_box_draws_a_data_line_on_the_demo_data → AssertionError: Lists differ: ['cover', 'evidence-history'] != []`
  - `broken: the demo's coverage left None on every merge → AssertionError: Lists differ: ['cover'] != []`

### 117. Count hook results per date in token-usage.json

- [#69](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/69) changed `scripts/token-usage.py`, `scripts/test_token_usage.py`, `scripts/demo-data.py` and `scripts/test_demo_data.py`.
  Each row of `docs/dashboard/token-usage.json` carries the four `--tools` counts next to its tokens: `bash`, `cut`, `reads` and `whole`. A tool call is keyed by its `tool_use` id and counts toward the reply whose line holds it. `tools()` and `count()` share `tool_blocks()` and `read_size()`, so `--tools` prints what it printed before. `demo-data.py` gives its token rows the same fields. 411 tests pass.
- **Break on purpose:**
  - `broken: the cut increment on a reply row adds 0 → AssertionError: {'bash': 1, 'cut': 0, 'reads': 1, 'whole': 1} != {'bash': 1, 'cut': 1, 'reads': 1, 'whole': 1}`

### 118. Show the hook counts per date in the Tokens panel

- [#70](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/70) changed `docs/dashboard/dashboard.js`, `index.html`, `kit/page/jobmatch-boxes.sha256`, `scripts/test_demo_data.py` and `scripts/test_spec_drift.py`.
  The Tokens panel gets a "Hooks at work" table: one row per date, with Bash results, Cut (count and share of the Bash results cut), Large Reads, and Whole (count and share of Reads of files over 8,000 bytes that were whole). Rows from before the hook counts are left out; with none, the table says what to run. #69 counted the fields, but nothing showed them. 415 tests pass.
- **Break on purpose:**
  - `broken: the Cut column sums bash instead of cut → AssertionError: Lists differ: ['2026-10-12', '10 (100.0%)', ...] != ['2026-10-12', '0 (0.0%)', ...]`

### 119. Count tool calls only on assistant lines

- [#72](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/72) changed `scripts/token-usage.py`, `scripts/test_token_usage.py` and `docs/dashboard/token-usage.json`.
  `tool_blocks()` records a `tool_use` only from a line whose `type` is `assistant`. Before, a Bash call's last line was often an `api-request-blob` line, which `count()` skips, so the call went uncounted. A request blob repeats earlier messages, `tool_use` blocks included. This supersedes #71 (closed), which committed the undercounted `token-usage.json`; this PR commits the corrected file.
- **Break on purpose:**
  - `broken: tool_use recorded from any line, not only assistant (type check no longer filters) → AssertionError: {'bash': 0, 'cut': 0, 'reads': 0, 'whole': 0} != {'bash': 1, 'cut': 1, 'reads': 0, 'whole': 0}`

### 120. Price token usage and estimate a Haiku operator

- [#73](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/73) changed `scripts/token-usage.py`, `scripts/test_token_usage.py`, `docs/dashboard/dashboard.js` and `docs/dashboard/token-usage.json`.
  Prices sit in one table, `PRICES`, checked on 2026-11-02 against the claude-api skill. The estimate prices the replies that call only Bash as mechanical, and runs them in a Haiku subagent: 105 replies (3.8%), $8.05 of $151.93 (5.3%). Net of Haiku's own cost and the re-read of their output, the saving is −$8.10 (−5.3%). The estimate moved from 6.2% to 16.0% to 5.3%, and the tests pin the last. **Dropped:** under the 10% bar the experiment set for building the step.
- **Breaks on purpose:**
  - `seen red: python scripts/test_token_usage.py against main's token-usage.py → 24 tests, FAILED (errors=5): the 3 CostTest and 2 RouteTest tests (no cost, mechanical or route).`
  - `broken: Haiku 5.5's long-prompt price dropped → AssertionError: 0.00100001 != 0.00500005 within 9 places (0.00400004 difference)`
  - `broken: an unsplit cache write priced as a 5-minute one → AssertionError: 0.002675 != 0.00425 within 9 places (0.0015750000000000004 difference)`
  - `broken: grep/head on a file counted as a filter → AssertionError: True is not false : grep -n def scripts/break.py`
  - `broken: a git diff without a stat flag counted as mechanical → AssertionError: True is not false : git diff main -- a.py`
  - `broken: what a mechanical reply added never counted as re-read → AssertionError: 0.0 != 0.0008 within 9 places (0.0008 difference)`
  - `broken: the cost clause shown for data with no costs → 61 of 62 boxes the same; 1 differ: token-legend (changed)`

### 121. Price the fresh-session simulation in dollars

- [#74](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/74) changed `scripts/token-usage.py` and `scripts/test_token_usage.py`.
  `--simulate` prices the fresh-session simulation in dollars. A fresh session whenever the context passes 100k cuts tokens read by 20.9%, but costs +$6.36 (+4.1% of $153.37): 48 restarts each write a starting context averaging 51,817 tokens, at the one-hour cache-write price. The 200k and 300k lines save nothing. **Dropped:** the 100k saving does not reach the 10% the decision rule needs, so CLAUDE.md's "One session per step" stays at 300k.
- **Breaks on purpose:**
  - `seen red: python scripts/test_token_usage.py on main's token-usage.py → 26 tests, FAILED (failures=1, errors=1); both are the new tests.`
  - `broken: a restart's write of its starting context left unpriced → AssertionError: 0.06 != -0.72 within 9 places (0.78 difference)`

### 122. Price the tool-result cap in dollars

- [#75](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/75) changed `scripts/token-usage.py` and `scripts/test_token_usage.py`.
  `--simulate` prices the tool-result cap in dollars. Capping each result at 2k tokens cuts tokens read by 17.8%, saving $8.55 (−5.3% of $160.03). At 5k it cuts 6.2%, saving $2.98 (−1.9%). Both are under the 10% bar, so the cap is dropped, with the two levers #74 dropped. No cap hook is proposed. These totals are not comparable with #74's run, since the transcripts grew in between.
- **Breaks on purpose:**
  - `seen red: python -m unittest scripts/test_token_usage.py on main's code → 27 tests, FAILED (failures=1, errors=1); the new cap test: KeyError: 'cap_cost'.`
  - `broken: the cap's dollar saving priced at the input price (p[0]) instead of the cache-read price → AssertionError: 0.0328 != 0.00168 within 9 places`

### 123. Add --compare: context per reply before and after the hooks

- [#76](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/76) changed `scripts/token-usage.py` and `scripts/test_token_usage.py`.
  `--compare` prints the context tokens per reply on each side of 2026-11-02, the day the hooks landed. Before: 2,172 replies on 5 days, median 86,996 tokens. After: 797 replies on 2 days, median 70,926. Both sides show 0.0% of replies past 300k. That is real, not a bug: the largest main session is 196,621 tokens, so this measure cannot show the effect yet.
- **Breaks on purpose:**
  - `seen red: CompareTest.test_context_read_after_a_session_passed_300k_is_the_share_past_it, run on the 100k threshold, reported AssertionError: 750000 != 400000`
  - `broken: the 300k line moved to 100k → AssertionError: 750000 != 400000`

### 124. Write the protocol for a one-task workflow comparison

- **Item 91's cheaper route, written down before either run:**
  [the protocol](comparison/protocol.md). It covers one unseen task, run once with the kit (A) and
  once with a minimal `CLAUDE.md` (B), B first. Nothing has been run.
- **The task:** Relative JSON Pointer support in `stefankoegl/python-json-pointer`, from
  `7c78531`, with the statement fixed word for word. It comes from none of jobmatch, wordtally or
  the replay set.
- **Hidden acceptance tests:** 44 methods and a reference implementation, held outside every
  repository and pinned by sha256. Pass, partial and fail are defined.
- **Fixed in advance:**
  - both runs on `claude-opus-5-5`, with A's implementer on `claude-haiku-5-5`, a named
    confound;
  - private GitHub repositories, by the maintainer's choice;
  - a cap of 48 million tokens with cache reads or 4.7 million without, 8 times item 90's
    baseline, and 6 hours of agent time;
  - the assistance rule and what gets recorded;
  - what result would justify the three-task comparison.
- **Not yet checked:** this session was not allowed to run the upstream code. Before run B, the
  maintainer checks that the hidden tests all fail at the starting commit and all pass with the
  reference appended.
- **No code or tests changed,** so there was nothing to break on purpose.
- **Still deferred:** both runs, the three-task comparison, keep-or-simplify, comparing another
  model, and everything item 90 left deferred.

### 125. Let a copy of the kit keep fewer auditors than the guard knows

- [#81](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/81) changed `scripts/test_auditor_guard.py`.
  This is [the comparison's](comparison/results.md#kit-defects-found-by-run-a) defect 1. Run A
  copied the kit without the three end-of-phase auditors, and the test's fixed count of five
  failed that copy's own CI. Now every read-only agent with Bash must be one the guard knows, and
  there must be at least one. A name the guard knows that has no agent is harmless. A second test
  runs the check on a scratch copy with only `plan-auditor` and `spec-auditor`, then adds an
  unknown auditor. A fixed it the same way in its own repository (its PR #3).
- `broken: the guard check wants exactly the guard's five auditors, as before → AssertionError: Items in the first set but not the second:`

### 126. Find a project's tests in a root tests.py, and count an error a test raised as red

- [#81](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/81) changed `scripts/evidence.py`,
  `scripts/spec-drift.py`, `scripts/seen-red.py`, `scripts/track-red.py` and their tests.
  This is the comparison's defect 2. python-json-pointer keeps its tests in one `tests.py` at the
  root.
  - `evidence.py` replayed every named test there as "not defined", and `spec-drift.py` read
    them as missing. Both now read `tests.py` as well, as A's PR #2 did.
  - `seen-red.py` copied in only `tests/`, so it refused with "no new test", and `track-red.py`
    ran the base's own `tests.py`. Both now copy in `tests.py` too. `track-red.py` needed no
    change to list them: `discover('tests')` already imports a root `tests.py`.
  - `track-red.py` turned away any `errors=` on the base as "an error, not an assertion". A's red
    runs were all `errors=`: the test raised AttributeError for a name the day adds, which is
    the red the spec asked for. The kit's own seen-red lines in items 108 and 115 are `errors=`
    for the same reason. Now an error a test raised counts as red. Only a test module that did not
    load (unittest's `_FailedTest`) is turned away, as before. Other runners are unchanged.
- **Seen red, on `main`'s scripts:** four of the five new tests failed, as below. The root `tests.py`
  test of `track-red.py` first passed on `main`, because it committed the new test into the base.
  It was rewritten to put the new test only in the working tree, as on a track's branch, and then
  failed.
- **Breaks on purpose:**
  - `broken: evidence.py greps tests/ only, as before → 1 failed` (run from a scratch copy of
    `break.py`: the test's `evidence.py` calls the kit's `break.py`, whose lock the outer run held)
  - `broken: TEST_PATH leaves tests.py out, as before → AssertionError: {'ContestTest.test_c': 'missing', 'RootTest.test_b': 'missing'} != {'RootTest.test_b': 'present', 'ContestTest.test_c': 'missing'}`
  - `broken: seen-red.py copies in tests/ only, as before → AssertionError: 2 != 0 : seen-red.py: no file under tests/ and no tests.py differs from main: there is no new test to see red`
  - `broken: seen-red.py copies in tests/ only, so track-red.py runs the base's tests.py → AssertionError: 1 != 0 : FAIL: C1.1: tests.T.test_double_a_string reports FAILED (errors=1) on 32f1d08: a test module did not load`
  - `broken: every error is an error again, as before → AssertionError: 1 != 0 : FAIL: C1.1: tests.test_more.M.test_triple reports FAILED (errors=1) on afa1b9e: a test module did not load`
  - `broken: NOT_LOADED never matches, so a module that did not load counts as red → AssertionError: 0 != 1`

### 127. Install what a replayed check needs before the Evidence replay runs it

- [#82](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/82) changed `.github/workflows/evidence.yml`
  and the setup in `README.md`. This is [the comparison's](comparison/results.md#kit-defects-found-by-run-a)
  defect 5. The workflow installed nothing, so a replayed check or break that needs a project
  dependency errored: in run A, Sphinx for C01.12's breaks. A fixed it in its own repository by
  installing its docs requirements (its PR #8). The kit now has a step "Install what the
  replayed checks need" before the replay, marked `PROJECT:`, so `git grep -n "PROJECT:"` lists
  it. By default it installs `requirements.txt` when there is one; README's setup step 3 says to
  put there what the project's own test workflow installs.
- A new `scripts/test_evidence_workflow.py` runs the step's own text in bash, in a scratch
  directory, with a stand-in `python` that records its arguments: it installs a
  `requirements.txt`, installs nothing without one, and comes before the replay. On `main` all
  three failed: "no step named 'Install what the replayed checks need' in evidence.yml".
- `broken: the install step looks for another file → AssertionError: Lists differ: [] != ['-m pip install -r requirements.txt']`

### 128. Replay a check judged by what it prints with the regex its break used

- [#82](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/82) changed `scripts/evidence.py`,
  its test and the manifest format in `specs/README.md`. This is the comparison's defect 6.
  `break.py --expect-stdout` sees a break in a check that prints a count and exits 0 (`grep -c`),
  but the manifest had no field for it, so `evidence.py` replayed such a check by its exit code
  and it passed with the break in (A's H01.2). An entry may now hold `expect_stdout`, which
  `evidence.py` passes to `break.py` as `--expect-stdout`; an entry without it runs as before.
- **Seen red, on `main`'s `evidence.py`:** the new test's entry with `expect_stdout` reported
  "The check passed with the break in: it cannot see this break." The test's first version
  counted `ok` in "broken", which holds it, so the count never changed and it was red for the
  wrong reason; it now counts words.
- `broken: evidence.py leaves expect_stdout out, as before → 1 failed` (run from a scratch copy
  of `break.py`: the test's `evidence.py` calls the kit's `break.py`, whose lock the outer run held)

### 129. Ship the kit's flake8 exclusion, stop handing out `rm -rf`, and print each break's manifest entry

- [#83](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/83) fixes the workflow
  comparison's kit defects 3, 4 and 7 (`kit/comparison/results.md`).
- **3. `scripts/` failed a whole-tree flake8** (2,852 problems, 2,796 of them line length; run
  A's S1A excluded them). Making them pass would rewrite nearly every file, so the kit ships
  `.flake8` with `extend-exclude = scripts`, and the README's style check setup says so, with the
  same line for ruff (40 problems at its defaults). `scripts/test_lint_config.py` checks both.
- **4. Claude Code refuses `rm -rf`.** CLAUDE.md has a pitfall bullet with what to do instead, and
  the one place the kit gave the command, the Day 12 example's Verify block, now relies on
  `clean`, which deletes the old reports.
- **7. A track PR kept no break arguments,** so run A's close rebuilt 15 breaks from the merged
  code. `break.py` now prints `manifest: {...}`, the entry for `specs/breaks/day-NN.json`
  (`expect_stdout` included), above its `broken:` line, or `manifest: none` with the reason when
  the replay could not run it as given. The PR template, CLAUDE.md and `specs/README.md` ask a
  track PR to record it. The `broken:` line stays last: `evidence.py` reads the last line.
- **Seen red, on `main`'s `break.py`:** the manifest tests found one output line where they
  wanted two; on `main`'s tree with no `.flake8`, the lint tests reported
  "'scripts' not found in ['']" and flake8's count.
- `broken: break.py prints no manifest line → FAILED (errors=1)`
- `broken: .flake8 leaves kit/ out instead of scripts/ → AssertionError: 'scripts' not found in ['kit']`

### 130. Let a break's check run break.py

- [#83](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/83). `break.py`'s lock is
  `.break-active` at the root, so a break whose check runs `break.py` (a break of `break.py`, or
  of `evidence.py`, as in item 128) was refused inside, and needed `break.py` run from a scratch
  copy. A break now hands its check `BREAK_LOCK`, a lock path in a directory of its own; a second
  break from another shell still meets the root lock and is refused.
- **Seen red, on `main`'s `break.py`:** "another break is active".
- `broken: break.py ignores the lock its parent names → AssertionError: 2 != 0 : break.py: the check fails without the break, so a failure with it proves nothing: break.py: another break is active (C:\Users\HackYourFuture\yusup\agentic-workflow-kit\.break-active); finish it, or delete the file`
- A near miss: breaking the other side, a parent that hands its check an empty `BREAK_LOCK`,
  passed: run under `break.py`, the test's own outer run takes the parent's lock, not the
  root's, so the inner run finds the root free. The break above, on the side that reads it, fails.

### 131. Add the six-kits plan: what to adopt, fix and improve

- [#84](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/84) adds
  `kit/six-kits-plan.md`, the plan from comparing this kit with six others, after both of Fable
  5.1's passes were checked against the code: five items to adopt now, three after the token
  re-measure (around 2026-11-09), what was dropped and why, and the order of the PRs. Committed
  so that each later PR's fresh session reads it instead of having it re-pasted. A first draft's
  implementer stop hook could not work (`test_count` reads committed trees) and is listed under
  Dropped.
- `broken: none → docs only; no behaviour to break`

### 132. Add the size-of-change ladder: area branch, short spec, day spec

- [#85](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/85), plan item 1. A table in
  `specs/README.md` ("Size of change", before "Short specs") with three rungs, what qualifies for
  each and what each keeps: take the lowest rung that qualifies and say which in the PR. It names
  the areas `pr-names.py` accepts, and a short spec records its defects as `Defect` lines
  (`made: none`), so `specs/_short-template.md` gains a Notes section with one. `CLAUDE.md` points
  at the table from "A day, in order"; `docs/architecture.md`'s "What kind of change?" diagram
  gains the area-branch arm.
- `broken: none → docs only, no check or code changed`

### 133. Count replies per merged PR in `token-usage.py --compare`, with a second `--split` date

- [#86](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/86), plan item 3.
  `--compare --split DATE` splits the main sessions' replies at a second date beside `HOOKS_DAY`,
  and each side prints its replies per merged pull request, the PRs merged on `main` from its
  first reply's date to its last's. The re-measure keeps the ladder only if that number falls.
  The PRs are read as `snapshots()` in `spec-drift.py` reads them (first-parent merges, and a
  squash only when GitHub gives it as merged), in a 15-line `merges()` so the tests need neither
  git nor gh. `--split` without `--compare` is refused.
- **Seen red, on `main`'s code:** `python -m unittest test_token_usage` → FAILED (errors=4).
- `broken: squashes counted whatever GitHub says of the PR → AssertionError: Lists differ: [(dat[34 chars]etime.date(2026, 11, 3), 86), (datetime.date(2026, 11, 4), 87)] != [(dat[34 chars]etime.date(2026, 11, 3), 86)]`

### 134. Replay short specs at their `change/<slug>` merge

- [#87](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/87), plan item 2.
  `scripts/evidence.py` replays a short spec, `specs/changes/<slug>.md`, at the merge of
  `change/<slug>` on `--ref` (or a squash commit that adds the spec), reading its `S-<slug>.N`
  criteria and taking its breaks from `specs/breaks/<slug>.json`; until then it reported every
  short spec as "not a day spec". `closing_spec()` recognises the same commits, so
  `close-evidence.py` and `evidence.yml` replay a short spec after its merge. The ladder's
  short-spec row drops "not replayed yet".
- **Seen red, on `main`'s code:** `python -m unittest test_evidence.ShortSpecTest test_close_evidence` → FAILED (failures=3, errors=1).
- `broken: the short spec's breaks read from specs/breaks/day-<slug>.json → 1 failed`

### 135. Report unticked criteria as not proven, and what proved each, in `evidence.py`

- [#88](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/88), plan item 4.
  `evidence.py` reports every criterion, not only the ticked ones. An unticked one is a
  `not proven` check that passes only when a `Not proven: <why>` line sits under it in the spec
  at the closing commit (read with `git show <close>:<spec>`, so a line added later does not
  count). Each ticked one gets a check naming what proved it: a test, a command, a break, or a
  reader. A break alone now proves a criterion; one proved by nothing gets one failure, and
  `broken: none → …` is not a break. Day specs and short specs both.
- **Seen red, on `main`'s code:** `python -m unittest test_evidence` → FAILED (failures=7) of 38;
  `main` skipped an unticked criterion and exited 0.
- `broken: the Not proven: lines read from the working tree, not the closing commit → AssertionError: 'FAIL  C1.2 not proven → no Not proven: line under it at' not found in …` (the full line is in the PR)

### 136. Give every spec-auditor finding one ending in the spec-change PR

- [#89](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/89), plan item 5. Each
  finding ends one way, one line each, in the spec-change PR: `fixed`, `known limit: <reason>`,
  `maintainer action: <what>` or `rejected: <reason>`, jobmatch's four endings, unchanged, so the
  two projects compare. A hand-off the auditor marks MISSING counts as a finding; a report with
  none is `Auditor findings: none`. `.claude/agents/spec-auditor.md` gives each finding a
  `One line:` for the PR to copy; the PR template gains a self-check line. Counting endings on
  the dashboard waits for data.
- `broken: none → docs only: no check reads the new lines, so there is nothing to break`

### 137. Give Defect lines an ID and `same-as:`, and count recurrences in `spec-drift.py`

- [#90](https://github.com/Yusuprozimemet/agentic-workflow-kit/pull/90), plan item 7, landed
  before the re-measure the plan put it after (`kit/lessons/item-7-before-remeasure.md`). Each
  day spec's Defect line takes an ID, `D<NN>.<n>`, and `same-as: <earlier ID>` when it repeats
  one; a short spec's take none, since nothing reads them. `spec-drift.py`'s `defect_lines()`
  reads them and `recurrence()` counts a line whose `same-as:` names an earlier line's ID; what
  it cannot place goes to `problems`, never raises. The console prints the count, and the
  dashboard's relabel panel gains a Repeats column; data without `defect_recurrence` draws as
  before, so `kit/page/jobmatch-boxes.sha256` is unchanged. `relabel.py` reads a line with an ID
  (on `main` its blind file dropped them) and strips `same-as:` with the tags.
- **Seen red, on `main`'s code:** the DefectTest tests → "module 'spec_drift' has no attribute
  'defect_lines'"; `test_relabel` → the blind file was empty.
- `broken: relabel.py's FIELD without same-as → AssertionError: '### D44-1 (Day 44)\nthe grep matched comments again.\n\n' != '### D44-1 (Day 44)\nsame-as: D21.2 · the grep matched comments again.\n\n'`
- `broken: spec-drift.py's recurrence() without the earlier-ID check → AssertionError: {'def[108 chars]1.1'}, {'id': 'D28.5', 'same_as': 'D30.1'}], '[183 chars]n>']} != {'def[108 chars]1.1'}], 'problems': ['D28.3: same-as: D21.9 na[196 chars]n>']}`

### 138. Rehearse a close's evidence replay on its PR, before the merge

- The first fix from the 2026-11-06 review of the kit's assessment (runtime reliability): the
  replay ran only after the closing merge, so a close whose evidence did not replay merged first
  (bearing D10.20). `close-evidence.py --rehearse <branch>` makes the merge as a commit on no
  branch (`git merge-tree --write-tree`, `commit-tree`), replays it in a scratch worktree, and
  writes `evidence-rehearsal.json`; no ref moves. `evidence.yml` now runs on every pull request
  and rehearses there, so "A closed day's evidence replays" can be required in branch protection.
  It does not replace the replay after the merge.
- **Seen red, on `main`'s code:** the six `RehearseTest` tests → "unrecognized arguments:
  --rehearse".
- **On real data:** bearing's Day 10 close, rehearsed at its PR's two sides (`87b6f33`,
  `7aef810`) → 5 failed: the four problems D10.20 found after the merge, the shared break name
  reported once per line that names it.
- `broken: the rehearsal commit given a subject that is not a closing merge's → AssertionError: 'all evidence holds' not found in 'not a closing branch: nothing to rehearse\n'`

### 139. Fail an unseen `new` criterion when `TRACK_RED_RUNNER` is unset; say "no refusal log yet"

- The second fix from the 2026-11-06 review of the kit's assessment (`kit/ASSESSMENT.md`: a green
  "not configured" is not proof). "Track tests seen red" passed every PR as "not configured" while
  the repository variable was unset, so a copied kit's first tracks merged green with no test seen
  red. `track-red.py` now reads the spec whatever the runner, and with no runner fails a track or
  short spec that owns a `new` criterion, naming them; branches that own none pass as "not
  applicable", as with a runner.
- `spec-drift.py`'s console line for the hooks gate said "no refusal log, refused" before
  `refusals.json` exists; it now says "no refusal log yet" (`gate_line`).
- **Seen red, on `main`'s code:** the three empty-runner `TrackRedTest` tests → "FAILED
  (failures=3)": "0 != 1 : not configured: ..." and "not configured" where "not applicable" was
  wanted; `GateReportTest` → "module 'spec_drift' has no attribute 'gate_line'".
- `broken: track-red.py passes an empty runner with new criteria → AssertionError: 0 != 1 : FAIL: TRACK_RED_RUNNER is not set, so the 1 tests Day 01 track A's new criteria (C1.1) name cannot be seen red; set it to the project's runner: unittest, pytest, maven, npm`
- `broken: spec-drift.py prints the old hooks gate wording → AssertionError: 'gate hooks: no refusal log, refused, 1 runs, $0.01' != 'gate hooks: no refusal log yet, 1 runs, $0.01'`

### 140. Check a copied kit's setup in one command: `scripts/setup-check.py`

- The third fix from the 2026-11-06 review of the kit's assessment: a copy's setup lives in
  GitHub's settings, where nothing the kit runs looks. This repository's own `main` has no branch
  protection and no `TRACK_RED_RUNNER`, and no check said so. `setup-check.py` prints one line per
  item, `ok` or `FAIL`: a pull request before merging on `main` and each kit check required by
  name, "A closed day's evidence replays" and "Track tests seen red" among them (classic
  protection or a ruleset), one more required check for the project's tests, `TRACK_RED_RUNNER`
  set to a runner `track-red.py` knows (a repository or a shared organization variable), Pages
  built by GitHub Actions, and each Markdown file outside `kit/` with a `<!-- PROJECT`
  placeholder left, with its lines (one in backticks is named, not left). A setting `gh` cannot
  read is a FAIL that says why. It exits 1 until every item passes, and only reads.
- The README's protection rule left out "Track tests seen red", which the text below it says to
  require: added to the JSON and the list. `test_setup_check.py` ties the script's check names to
  the workflows' job names, the README's rule and `track-red.py`'s runners.
- **On this repository:** 21 of 22 items need setup: no protection on `main` (10 lines),
  `TRACK_RED_RUNNER` unset, and 10 files with placeholders, as a kit should have; Pages ok.
- **Seen red, on `main`'s code:** the new tests → "FileNotFoundError: ... setup-check.py"; with
  the script copied in, `test_the_readme_rule_requires_the_same_checks` → "FAILED (failures=1)".
- `broken: setup-check.py ignores a ruleset's required checks → AssertionError: Lists differ: ['main requires "Description uses the temp[522 chars]t's"] != []`
- `broken: setup-check.py passes a setting it cannot read → AssertionError: Lists differ: [] != [('FAIL', 'branch protection on main: cann[34 chars]n)')]`

### 141. A runner command of the project's own; which controls each agent gets; `setup-check.py --kit`

- **`TRACK_RED_RUNNER` as a command.** A project on Gradle, Go or anything but the four runners
  could only leave the variable unset, which fails every track that owns a `new` criterion. A
  value holding `{test}` (`./gradlew test --tests {test}`) is now the project's command: split
  as a POSIX shell would, run without a shell, `{test}` replaced by each test's name. With no
  summary line to read, the exit code is the result, so a base that fails to build counts as
  red: the `seen red:` line shows the output's last line and the exit code to read. The program
  is looked up only when a track has tests to run, and a missing one is a configuration error
  (exit 2), as an unknown runner is. `setup-check.py` accepts the same values.
- **Which controls each agent gets.** A README table: each agent's tools, the hooks that act on
  it (`step-guard.py` on the main session, `auditor-guard.py` on the five auditors with Bash,
  `read-guard.py` on all, `cap-output.py` on all with Bash), and what checks its work before it
  reaches `main`.
- **`setup-check.py --kit`.** On the kit, the 10 Markdown files' placeholders were 10 FAIL lines
  of an exit 1 that says nothing: they stay on purpose. `--kit` reports them as one `ok` line, so
  the exit code names what the kit's settings lack. **On this repository:** 2 of 13 items need
  setup: "a pull request before merging" is not required on `main`, and `TRACK_RED_RUNNER` is
  unset.
- **Seen red, on `main`'s code:** the two command tests → "FAILED (failures=2)", `main` refusing
  the command as an unsupported runner; `test_setup_check` → "FAILED (failures=3, errors=3)",
  no `TEMPLATE` and no `kit` argument.
- `broken: track-red.py reads a command's exit 1 on the base as no failure → AssertionError: 1 != 0 : FAIL: C1.1: tests.test_app.T.test_double_a_string reports FAILED (failures=1) (exit 1) on b1b962a: it does not see the change`
- `broken: setup-check.py --kit still fails each kept placeholder → AssertionError: Lists differ: [('FAIL', '<!-- PROJECT left in CLAUDE.md, l[53 chars] 1')] != [('ok', "--kit: 2 Markdown files keep their [44 chars]ld")]`
- `broken: track-red.py runs a command whose program is missing → AssertionError: 1 != 2 : Traceback (most recent call last):`

## v3: the driver's tooling and dashboard

Sources: the driver (`agentic-workflow-driver`) at its tag `dashboard-v3` (`50a4f50`), the kit at
its tag `kit-v2` (`bddfbb7`), and their common base, the kit at `393dda6`, which the driver was
started from on 2026-11-06. Manifest: [`v3-manifest.md`](v3-manifest.md).

### 142. The inventory, the decisions and the order of the pull requests

The driver ran 25 Days on the kit's workflow and changed it as it went: `scripts/` became
`tooling/<group>/`, the dashboard was rebuilt in `dashboard/` (about 34,000 lines with its tests,
where the kit's is about 3,400), and it added three agents, 22 scripts and the rules that go with
them. A project copied from the kit today starts without any of that; woordjes was copied from
`bddfbb7` on 2026-12-26 and waits for this. No code changes in this item: it records what was
found and decided.

- **The inventory.** Of the driver's 295 files in `tooling/`, `dashboard/`, `.claude/`, `.github/`,
  `docs/` and `specs/README.md`: 179 go to the kit as they are, 78 go with changes, 38 stay the
  driver's. Each has a row in the manifest with its treatment, the pull request that brings it
  and what changes.
- **What the changes are.** Day and pull request numbers from the driver's history held as
  constants (`SPLIT_FROM = 12`, `PR_LAYERS_FROM = 16`, `FROM = 437`, `PLAN_LINES_FROM = 11` and
  eight more); the driver product's lists (its seven abilities, its test groups, the page's gate
  list `PIPE`, the level cards); `driver/tests` and other paths of the driver's; two imports of
  the `driver` package; `driver-runs.json` treated as required; placeholders the driver filled
  in; and tests that read the driver's own specs, notebook and tables.
- **Decided by the maintainer, 2026-12-26:**
  1. The kit takes the driver's layout: `tooling/<group>/`, `tooling/tests/`, `dashboard/`.
  2. Graph 11 and the driver's run counts stay in the page as optional, drawn where a driver ran
     the project; `driver reviewer` stays a `found:` value. The counter itself
     (`tooling/counts/driver-runs.py`) stays the driver's.
  3. The driver's note and pull request numbers in copied code stay as written; rule text that is
     edited anyway says whose they are.
  4. The counts move to the `dashboard-data` branch, with its two session hooks and
     `recheck.yml`. The new build reads the counts from nowhere else, so the closing PR no longer
     commits `docs/dashboard/token-usage.json`, `refusals.json` and `gates.json`.
  5. The merge gate is CI and the auditors, and the maintainer's merge is a go-ahead, as the
     driver's CLAUDE.md states it: no required review, and administrators held to the checks.
     This becomes the rule for every project made from the kit.
  6. The "pulls on the gap" panel (#113) is dropped: it is not in the new page. The field it
     read, `rows[].gap_full`, is still written, so it can be ported later.
  7. Day thresholds default to Day 1: a new project has no earlier Days to leave out.
  8. `kit/replay`'s 16 spec-auditor cases stay apart from the new `specs/agent-cases/`: the two
     formats have not been compared.
- **The order, eight pull requests.** Each brings copies checked by hash against the tag, with
  its hand edits listed, and carries an `Oversized:` line.
  1. This record.
  2. The layout move only: `scripts/` to `tooling/<group>/`, the page and its build to
     `dashboard/`, every reference updated, no behaviour changed.
  3. Guards, breaks and evidence, and the track gates, with `track-breaks.yml` and the spec
     rules that name them.
  4. Token counts, plan links and the dashboard as a copy, with `replay-history.py`,
     `publish-counts.py`, `dashboard.yml` and `recheck.yml`. The old page goes;
     `kit/starter-check.py` is reworked for the new one, and `kit/compare-page.py` with
     `kit/page/` is retired.
  5. The dashboard made the kit's: thresholds and the driver's lists into
     `dashboard/config.json`, driver runs optional, the page's text, gate list and tables, and
     the PR template's user story.
  6. The agents: track-reviewer and `brief-check.py`, agents with cases, the relabel once a
     phase, the spec-auditor's brief, the close's views, the phase table, the outside review.
  7. Code size and its hook, `setup-check.py`, the `tests.yml` skeleton, `pre-push.py`,
     `pr-times.py`, `tooling/README.md`.
  8. The docs: CLAUDE.md's five principles and `docs/procedure.md`, the README, the workflow and
     architecture pages, the instrument-auditor, `SOURCE.md`, and the tag `kit-v3`.
- **Between pull request 4 and the tag `kit-v3` the kit is not to be copied:** its page still
  says the driver's things until 5, and its rules are whole only at 8.
- **Not checked yet,** each left to the pull request that brings the file: whether `plan-links.py`,
  `agent-cases.py` and the cell view accept empty `specs/plan/`, `specs/agent-cases/` and
  `specs/fixes.json`; whether `.gitignore` covers the new state folders; who writes
  `driver-runs.json` when the driver runs another project; the build on a repository with a
  GitHub remote and no pull request.
- **A correction of mine.** The report first gave 177 as is and 80 with changes. Two files,
  `tooling/close/relabel.py` and its test, were "with changes" only for `driver reviewer`, which
  decision 2 keeps: 179 and 78. The four readers' own totals did not add up either; the counts
  here are from their per-file lines, which the manifest's generator counted again.

### 143. The layout move: `scripts/` to `tooling/<group>/`, the page and its build to `dashboard/`

Pull request 2 of item 142's order. Every file keeps the kit's content; only where it is and the
paths that name it change. The driver's own versions of the tools arrive from pull request 3 on.

- **Moved, 52 files.** The 47 files of `scripts/` go to the places the manifest gives them:
  `tooling/breaks/`, `close/`, `counts/`, `gates/`, `guards/`, `start/`, their tests to
  `tooling/tests/<group>/`, and as in the driver `token-usage.py` with its test stays at
  `tooling/`, `test_setup_check.py` beside `setup-check.py`. `spec-drift.py` and `demo-data.py`
  go to `dashboard/build/`, their tests to `dashboard/tests/`, `docs/dashboard/` to
  `dashboard/page/`, and `spec-drift.config.json` to `dashboard/config.json`.
- **Equal to the driver's at `dashboard-v3`, 21 files,** by sha256 with line endings normalised:
  the 19 scripts and tests the manifest marks "as is, PR 2", `.claude/agents/plan-auditor.md` and
  `.github/workflows/evidence.yml`, which brings one change that is not a path: the replay job
  stops after 30 minutes. The seven hook commands in `.claude/settings.json` equal the driver's.
- **References.** The rules and what a tool reads name the new paths: `CLAUDE.md`, `README.md`,
  `AGENTS.md`, `specs/README.md`, `docs/`, the agent briefs, the four workflows, the PR template,
  `.gitignore`, the first column of `kit/SOURCE.md`, `kit/starter-check.py` and
  `kit/compare-page.py`. `spec-drift-tests.yml` runs every test under `tooling/` and
  `dashboard/tests/`. `.flake8` leaves out `scripts,tooling,dashboard`: `dashboard/` because the
  build and its tests were under `scripts/` before, `scripts` because `test_lint_config.py`, the
  driver's, asserts it.
- **Left as written:** the records under `kit/` (`CHANGES.md`, the manifests, `jobmatch/`,
  `examples/`, `lessons/`, `comparison/`, the six-kits pages, `ASSESSMENT.md`) name the paths of
  their day. Six links in `ASSESSMENT.md` pointed into `scripts/`; their targets follow the files.
- **The dashboard reads history, so its path rules know both layouts.** `work_kind`,
  `NOT_WRITTEN`, `NOT_CODE_DIRS` and two `git` excludes in `spec-drift.py` sort each merge's files
  by path. They keep `scripts/` and `docs/dashboard/` for the merges before the move and gain
  `tooling/` and `dashboard/` for those after it. The table test has rows for both.
- **Three boxes of the saved page comparison changed,** `evidence-checks`, `gate-report` and
  `token-hooks`: each draws a "run `python scripts/...`" line on jobmatch's data, which now names
  the new path. `kit/page/jobmatch-boxes.sha256` is rewritten with `--write`, three lines.
- **Checked.** The 25 test files ran 547 tests on `main` and run 547 at their new paths.
  `spec-drift.py --out` from the old place and from the new gave the same data on this
  repository's history, the time of the run and `script_edited` apart. `check-links.py` on every
  Markdown file names the same four placeholder lines as on `main`; `setup-check.py --kit` prints
  the same 11 `ok` and 2 `FAIL`.
- **Seen failing.** At the new paths, before the hand edits, 5 of the 25 test files failed: each
  looked beside itself for a file that is now a folder or two away (`track-red.py`, `evidence.py`,
  `token-usage.py`, `spec-drift.py`), and 12 tests of `test_spec_drift.py` wrote a scratch
  `dashboard/config.json` into a folder with no `dashboard/`.
- **Mistakes of mine, caught before the commit.** The first rewrite replaced every old path by
  its new one, which was wrong in three kinds of place: the history rules above (the old path was
  the point); a scratch file's name, which became a path; and the "Source path" column of
  `kit/SOURCE.md`, which is jobmatch's path, restored from `main`.
- **A session's hooks name the old paths until it ends.** Claude Code reads the hooks at a
  session's start. A session open when `scripts/` leaves its checkout runs
  `python scripts/read-guard.py`, which exits 2 for a missing file, and every Bash, Read and Edit
  is refused. This pull request was made in a scratch worktree for that reason. After the merge:
  pull in a terminal, then start a new session. `CLAUDE.md` has the pitfall.

### 144. Guards, breaks and evidence, and the track gates, from the driver

Pull request 3 of item 142's order. The tools arrive at the driver's content at `dashboard-v3`;
the rules that name them are edited by hand.

- **Copied as they are, 28 files,** each equal to the driver's by sha256 with line endings
  normalised: 12 new, 15 in place of the kit's, and `test_track_red.py`, which was equal already.
  New: `break-lines.py`, `track-breaks.py`, `lost-asserts.py`, `session-size.py`, `path_map.py`,
  their five tests, `test_auditor_clone.py` and `test_guards_root.py`. Grown: `break.py`, `close-evidence.py`, `evidence.py`,
  `invariants.py`, `auditor-guard.py`, `step-guard.py`, `refusal_log.py`, their seven tests and
  `test_seen_red.py`.
- **Copied with changes, 5 files.** `seen-red.py`: `driver/tests` out of `TESTS` and the
  docstring. `track-red.py`: `driver/tests` out of the listing; that it no longer fails where
  there is no `tests/` stays. `tooling/guards/README.md`: the move was the kit's #116, and the
  `file-size.py` row waits for its script in pull request 7. `tooling/path-map.json`:
  `{"moves": [], "splits": []}`. `.github/workflows/track-breaks.yml`: one step installs numpy.
- **In steps, 3 files.** `.claude/settings.json` gains the driver's hook line for
  `session-size.py`, after every tool call. `pr-checks.yml` gains the lost-asserts step, Python
  with numpy in "Frozen files stay unedited" (the holds are read with the dashboard's parser),
  the requirements install before the seen-red run, and the driver's 15-minute timeout on each
  of the nine jobs. `specs/README.md` gains the rule on a break's report, `break.py --record` with
  `break-lines.py`, the Linux report, re-record and retire, the path map, and `--text-only`.
- **Day thresholds.** None is in the copied code. The driver's rule "From Day 12 a track records
  each break so" is the kit's from Day 1 (decision 7).
- **Left for later pull requests,** though the driver has them beside these rules: the "Red
  today" and `Assumed` rules and the three new sections of `specs/README.md` (6, with the
  spec-auditor's brief and the track-reviewer), the `rehearsal` value of `found:` (5, with the
  dashboard that reads it), `pre-push.py` running `--text-only` (7), and "A track's breaks
  replay" in the required checks (7, when `setup-check.py` names it). The implementer's brief
  and the PR template still describe a break without `--record` (6 and 5).
- **`CLAUDE.md` and `README.md`,** the kit's own: `seen-red.py --expect` and what it refuses,
  the check run twice and `--restore`, a recorded break and its replay in CI, the lost-asserts
  warning, the session-size warning, the auditor guard's wrappers, fetch and content hash.
- **Checked.** 32 test files run 719 tests; 25 ran 547 before. `setup-check.py --kit` prints the
  same 11 `ok` and 2 `FAIL`; `starter-check.py` passes its 5 steps; `compare-page.py` finds 70 of
  70 boxes the same; `check-links.py` names the same four placeholder lines. On this branch
  `track-breaks.py` finds no Day to check, `lost-asserts.py` no test removed and `invariants.py`
  nothing frozen. From item 142's "not checked yet": `.gitignore` covers what these guards write
  (`.claude/state/`).
- **Seen failing.** Before the hook line, `test_session_size.py` failed 1 of its 5 tests: no
  command in the settings named the guard. `seen-red.py --base origin/main` on each of the 15
  new or changed test files: 11 gave a `seen red:` line, and 4 failed but were refused for what
  their failure line held (`test_break.py` a value unittest shortened to "[N chars]";
  `test_break_lines.py`, `test_track_breaks.py` and `test_guards_root.py` a path on this
  machine).
- `broken: the session-size hook names a folder the guard is not in → AssertionError: 2 != 0 : can't open file`
- `broken: seen-red no longer takes a test beside its script under tooling/ → AssertionError: 2 != 0 : seen-red.py: no test file differs from main (under a tests/ folder, a tests.py at the root, or a test_*.py under tooling/): there is no new test to see red`
- `broken: track-red lists no test of a root tests.py → AssertionError: 1 != 0 : FAIL: C1.1: `T.test_double_a_string` matches 0 tests on the head, not one`
- **A mistake of mine, caught by CI.** The manifest gave `track-breaks.yml` as "as is", and I
  copied it so. Its first run failed: `ModuleNotFoundError: No module named 'numpy'`.
  `track-breaks.py` reads the criteria in force with the dashboard's parser, the driver's root
  `requirements.txt` names numpy, and the kit has no such file. Here numpy was installed, so no
  local run showed it. The workflow now installs numpy itself; 178 as is and 79 with changes.
- **Manifest rows corrected,** six: `track-breaks.yml` is "with changes"; `test_track_red.py`
  came in pull request 2; `seen-red.py`, `track-red.py`, the guards' README and `pr-checks.yml`
  say what this pull request found.
- **Open.** A project copied before the layout move whose closed Days name `scripts/` paths
  needs those moves in its own `tooling/path-map.json`: the kit's map is empty because the kit
  has no Day. Nothing here writes them.

### 145. Token counts, plan links and the dashboard as a copy, from the driver

Pull request 4 of item 142's order. The dashboard arrives as the driver's at `dashboard-v3` and
still says the driver's things: pull request 5 makes it the kit's. Until the tag `kit-v3` the kit
is not to be copied.

- **Copied, 150 files; 136 equal to the driver's by git blob.** The build (`dashboard/build/`,
  38 files with its pipeline), the page (`dashboard/page/`, 47 files: 24 stylesheets, 21 scripts,
  `index.html`, `file-stations.json`), its tests (`dashboard/tests/`, 52 files),
  `dashboard/README.md` and `__init__.py`, `token-usage.py` with its four tests, `replay-history.py`,
  `plan-links.py`, their two tests, `dashboard.yml` and `recheck.yml`. Of the 136, the manifest
  marks 109 "as is"; 27 are "with changes" whose edits are pull request 5's (thresholds, the
  driver's lists, the page's text) and need none for the tests to pass.
- **Copied with changes, 14 files.**
  - `plan-links.py`: `PLAN_LINES_FROM` is 1 (decision 7), `BACKFILL_DAYS` the Days before it,
    and the backfill file is read only where there is such a Day. The driver's tests run on a
    scratch project that sets Day 11; `test_spec_drift_plan.py` sets it too.
  - `replay-history.py`: `driver`, `hooks`, `rules` and `run-steps.py` out of `READS`; the
    live-only state is for any variable ending in LIVE_CLI.
  - `publish-counts.py`: a counter the project does not have (`driver-runs.py` stays the
    driver's, `pr-times.py` comes in pull request 7) is not run. As copied, each count printed
    two failure lines, and this pull request turns the session hooks on.
  - `recheck.yml`: with no rows on `dashboard-data` it says so in a notice and re-checks
    nothing. As copied it would have failed after every merge to `main`, here and in every new
    project: `replay-history.py` exits 2, "--since is needed until --out exists".
  - `dashboard.yml`: two lines of wording, the driver's counts being optional.
  - Seven tests of the dashboard that read the driver's own files: `test_demo_data.py`,
    `test_publish_counts.py`, `test_spec_drift_defects.py`, `test_spec_drift_notebook.py`,
    `test_spec_drift_plan.py`, `test_spec_drift_stories.py`, `test_views_pr_times.py`. Four
    tests are skipped, each with the reason: no `driver-runs.py`, no Ability: line in the pull
    request template (5), no `tests.yml` and no `pr-times.py` (7).
- **In steps, 5 files.** `.claude/settings.json` gains the driver's two hooks that publish the
  counts at a session's start and end (decision 4). `dashboard/config.json` gains `test_count`.
  `pr-checks.yml` gains the job "Plan links quote the plan's words". `spec-drift-tests.yml` runs
  everything under `dashboard/tests/` as one unittest run and filters on the new paths.
  `specs/README.md` gains the `Plan:` line, overdue commitments and `fixes.json`.
- **The kit's own.** Empty tables where a tool reads one: `specs/fixes.json` and
  `specs/plan/promises.json` (`[]`), `dashboard/page/plain-promises.json` and `user-stories.json`
  (`{}`), `fix-stations.json` with no station. `specs/_template.md` has the `Plan:` line.
  `CLAUDE.md`: the close no longer commits the counts, where the page reads them, how the
  re-check history starts. `README.md`: the data branch needs no setup. `.gitignore`: the data
  branch's files, and two that pull request 3 should have brought (`evidence-rehearsal.json`,
  `/.break-active*`).
- **Gone.** The old page (`dashboard/page/dashboard.js`, `dashboard.css`), the committed
  `dashboard/page/token-usage.json`, and `kit/compare-page.py` with `kit/page/`: it compared the
  old page's boxes on jobmatch's data, and the new page has neither those boxes nor that data's
  shape. The "pulls on the gap" panel goes with the old page (decision 6).
- **`kit/starter-check.py`, reworked.** Step 4 boots the built page's own data in node through
  the dashboard's harness: no error, nothing logged, the example banner showing. The old step
  read each box's HTML; the new harness gives none. Its one exemption inside a test is gone with
  that test.
- **`tests.yml` waits for pull request 7.** The manifest gave it to 4 and item 142's order to 7.
  Its jobs are named by `pre-push.py`, `pr-times.py` and `setup-check.py`, all in 7, and its
  dashboard job would not be a required check until then; so the dashboard's tests stay in
  "Drift and gap move when they should", which is required.
- **Checked.** `dashboard/tests/` runs 744 tests, 4 skipped; the 35 test files under `tooling/`
  run 615. Before, 32 files ran 719 in all. `starter-check.py` passes its 5 steps;
  `setup-check.py --kit` prints the same 11 `ok` and 2 `FAIL`; `plan-links.py` passes on the
  empty list. From item 142's "not checked yet": `plan-links.py` and the cell view accept the
  empty `specs/plan/promises.json` and `specs/fixes.json`; `.gitignore` covers what the count
  writes (`.claude/state/publish-counts.log`).
- **Seen failing.** After the copy, before any edit, 10 of the dashboard's 743 tests failed:
  six opened a file the kit does not have (`driver-runs.py`, `pr-times.py`, a case set, two
  of the page's tables, `specs/fixes.json`), four asserted what only the driver has (its
  notebook's first six Days, a table of fix stations, the template's ability list, the two
  session hooks). After `plan-links.py` took Day 1, two
  tests of `test_spec_drift_plan.py` failed until they set Day 11 themselves.
- `broken: plan-links reads the backfill file whatever Day the lines start at → FAILED (errors=1)`
- `broken: plan-links asks for Plan: lines only from Day 11 → AssertionError: Tuples differ: (11, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) != (1, [])`
- `broken: publish-counts runs a counter the project does not have → AssertionError: 2 != 0`
- `broken: replay-history takes only the driver's variable as live → AssertionError: Lists differ: ['live only', 'not runnable', 'not runnable'] != ['live only', 'not runnable', 'live only']`
- `broken: the session hooks no longer publish at a session's end → AssertionError: False is not true : SessionEnd`
- **Two more breaks, not recorded.** `tests` out of `READS` fails the key test, but `break.py`
  refuses its report for the commit hash in it; the test is the driver's. A page script that
  throws, committed and removed again, stops `starter-check.py` at step 4: "error 'broken on
  purpose'".
- **A mistake of mine, caught by a break.** My first test of the Day 1 setting set the value
  in its fixture and then asserted it, so `PLAN_LINES_FROM = 11` passed it. It now reads the
  module as it is, in a class with no fixture.
- **Manifest rows corrected,** 21: `recheck.yml` and `test_spec_drift_plan.py` are "with
  changes"; `test_spec_drift_view_cell.py` and `test_views_learning.py` are "as is", passing
  unchanged on the empty tables; `tests.yml` moves to 7; the others say what this pull request
  did and what is left for 5. Still 178 as is and 79 with changes.
- **Left for later pull requests.** The page's text and lists, the Day thresholds in the
  dashboard's counts and whether `PLAN_LINES_FROM` joins them in `dashboard/config.json` (5).
  `docs/architecture.md` still draws the close committing `token-usage.json`, and
  `kit/SOURCE.md` still lists the files retired here (8). "Plan links quote the plan's words" is
  not a required check until `setup-check.py` names it (7).
- **Open.** `READS` holds no folder for a project's own code: a change there measures nothing
  again until the project adds its folder, and nothing warns of it. `recheck.yml` has not run:
  it starts on a push to `main`. The session hooks will push to `dashboard-data` from the first
  session after this merges; the branch does not exist yet.

### 146. The dashboard made the kit's: the driver's thresholds, lists and words out

Pull request 5 of item 142's order. Until now the page and its counts still said the driver's
things: its Days 12, 13 and 16, its seven abilities, its test folders, its history in the page's
words. They now read the project file, `dashboard/config.json`, and a project that names nothing
there gets every count from Day 1.

- **Where a count starts: `counted_from`.** Seven starts that were constants of the driver's
  history are settings, each 1 where the project names none (decision 7): `rehearsal` (was
  `SPLIT_FROM = 12` and `ONE_DAY_SPLIT`), `pr_checks` (`PR_LAYERS_FROM` and `PRF_FROM`, 16),
  `track_reviewer` (13), `catchable` (16), `defect_step` (`ONE_DAY_FROM = 16`), `pr_times` (a pull
  request, `FROM = 437`) and `plan_lines`. One loader reads them, `project_config()`; the modules
  keep their constants' names.
- **`PLAN_LINES_FROM` joins them,** which item 145 left open. `plan-links.py` reads
  `counted_from.plan_lines` from the same file, and the backfill is named after the Days before
  it, `links-days-01-NN.json`: the driver's `links-days-01-10.json` is what its Day 11 gives. The
  plan graph takes the name from `plan-links.py`. `REFERENCE`, the driver's first commit, is gone
  with the `reference` field, which the page never read.
- **A count that starts at Day 1 is not said to start anywhere.** The gates' words ("from Day
  16", "until Day 12") are built from the settings and left out at 1, in the build and in the
  page's sentence on CI. The fixed lines of the page's scripts lost theirs.
- **Abilities and tests are the project's.** `abilities` (key, name, role and, optionally,
  `run_use`) replaces the driver's seven. The kit ships `[]`, and then a pull request with no
  `Ability:` line is not a problem. `run_use` replaces the table that mapped the driver's keys to
  what its run log shows. `test_groups` names the project's own test groups; left out, `tests/`
  is one group; the kit's two groups stay in the code. The test inventory lists the whole tree
  where it listed the driver's three folders, and the merge graph sets the tests the criteria
  name beside the project's own groups (`own_tests`), where it read the group `driver`.
- **A driver's runs are optional (decision 2).** `driver-runs.json` is no longer reported as
  missing from the data branch; graph 11 says "no driver has run this project" and stays empty;
  "abilities used in a real run" is drawn only where a driver started a step; the level cards
  name no Day of the driver's trial.
- **The page's words.** `index.html` at 19 spots; the gate list in `common.js` (the style command
  and the project's tests where it named `ruff` and `test-parallel.py`, no Jira, no Day numbers);
  `model.js`, `gel-protein.js`, `draw.js`, `budget.js`, `cell.js`, `merge.js`, `proofreading.js`.
  "The kit's figure" is "the plan's baseline": the build reads it from the plan's yardstick
  table, whoever recorded it. The link to the tag `dashboard-v1` is gone.
- **The file map's table.** In `file-stations.json` the driver's three app groups are one,
  `src/`, for a project to rename; `driver/tests/`, `test-parallel` and `docs/trial/` are out.
- **The example page is a shop's:** seven made-up abilities, four with a `run_use`, so that it
  draws "In real runs" in each of its states; its test groups are the kit's.
- **The pull request template** is the driver's (user story, after this merges, evidence, where to
  look, defects, a self-check in five groups), with the ability list and the contract as
  placeholders. CI asks a description for "## User story" too. The template names five tools
  that arrive in 6 and 7 (`pre-push.py`, `brief-check.py`, the track-reviewer, `agent-cases.py`,
  `close-views.py`): until then their boxes are deleted, as it says of a group that does not
  apply.
- **Spec rules.** `found:` takes `CI`, `rehearsal` and `driver reviewer`, from Day 1, and names the
  setting for a project that took one up later; the `Plan:` rule names the setting where it named
  the constant. `at:` and `catchable:` wait for `relabel.py` (6), which strips them from the
  blind file, and `found: track-reviewer` for its agent (6).
- **Tests.** The driver's tests whose made-up Days assume its history set those Days themselves:
  `late()` in `dashboard_views_common.py`, `patch_all` in the defects' tests. New tests: the
  kit's counts all start at 1; the project file names a later start; a project that names no
  ability, in the count and on the page; a project that names its own test groups; the stream
  names no Day; `plan-links.py` reads the file and names the backfill. The template test, skipped
  in 4, runs: the template's list must be the project file's keys.
- **Checked.** `dashboard/tests/` runs 748 tests, 3 skipped (744 and 4 before); the 35 test files
  under `tooling/` run 617 (615). `starter-check.py` passes its 5 steps on the commit;
  `setup-check.py --kit` prints the same 11 `ok` and 2 `FAIL`.
- **Seen failing.** After the edits, before any test was changed, 62 of the 744 failed (48
  failures, 14 errors). On `main`'s code, by `seen-red.py --base origin/main`, the new tests
  reported "8 != 0 : ['at', 'catchable', 'page_ci', 'page_split', 'pr_layers', 'reviewer',
  'split', 'times']" (the counts start at 1), "1 != 0" (no ability to miss), "{'driver': 2,
  'live': 0, 'gap': 2, 'tooling': 2} != {'project': 4, 'gap': 2, 'tooling': 2}" (the project's
  tests), "['From Day 16 CI'] != ['CI is a gate in the stream (found: CI in the Notes), with 0 so
  far.']", and "FAILED (errors=2)" for `plan-links.py`, which had no `plan_lines_from`.
- `broken: a count that starts at Day 16 where the project file names no Day → AssertionError: 8 != 0 : ['at', 'catchable', 'page_ci', 'page_split', 'pr_layers', 'reviewer', 'split', 'times']`
- `broken: driver-runs.json reported as missing from the data branch → AssertionError: 'driver-runs.json' unexpectedly found in ['token-usage.json', 'refusals.json', 'gates.json', 'sessions.json', 'counted.json', 'driver-runs.json', 'replay-history.json', 'pr-times.json']`
- `broken: a pull request with no ability is a problem where the project names none → AssertionError: 1 != 0`
- `broken: the project's own test groups are not marked own → AssertionError: {'project': False, 'gap': False, 'tooling': False} != {'project': True, 'gap': False, 'tooling': False}`
- `broken: plan-links starts the Plan: lines at Day 11 where the project file names no Day → AssertionError: Lists differ: [11, 11, 11, 1] != [11, 1, 1, 1]`
- `broken: the stream names Day 1 as the Day CI became a gate → AssertionError: Lists differ: ['From Day 1 CI'] != ['CI is a gate in the stream (found: CI in the Notes), with 0 so far.']`
- `broken: graph 11 says the driver's run log is not counted yet where no driver ran → AssertionError: 'the run log is not counted for this project yet' != 'no driver has run this project'`
- **Mistakes of mine.** The 14 errors: `project_config()` returned two names no module held, and
  the tests' `use_project` reads each name back from the module before it sets it. Three new
  tests first compared long lists, and `seen-red.py` refused their reports for "[40 chars]":
  they assert a count or a short list now. The first run of the breaks stopped at the first
  arrow it printed, on this machine's code page, and its manifest lines held this machine's path
  to Python: run again with UTF-8 and `python`.
- **Manifest rows corrected,** 22. Nine files marked "as is" needed an edit: the merge graph, graph
  11's view and the data branch's reader, and six test files or fixtures. Two marked "with
  changes" needed none and equal the driver's by git blob (`test_page_pr_times.py`,
  `test_views_gel_protein.py`). Now 171 as is and 86 with changes.
- **Left for later pull requests.** The rules for `at:`, `catchable:` and `found: track-reviewer`
  (6). The job pattern of the pull request times takes any "<name>, shard N", and the kit's two
  test groups say `spec-drift-tests.yml` runs them, until `tests.yml` arrives (7). The gate list
  and the file map still show tools that arrive in 6 to 8. `README.md`'s setup step and
  `docs/architecture.md`'s box for `dashboard/config.json` do not name the new fields (8).
- **Open.** `READS` in `replay-history.py` still holds no folder for a project's own code (item
  145): it did not move to the project file here. The roles "rung" and "rail" and `run_use` are
  the driver's model of a product: a project whose product has no such split names every ability
  a rung. `src/` in `file-stations.json` is a guess at where a project keeps its code.

### 147. The agents: the track-reviewer, agents with cases, the relabel once a phase, from the driver

Pull request 6 of item 142's order. A brief is now checked against the tree and read by an agent of
its own before the implementer starts, a brief can be counted on known cases, and the close prints
its defect views. CLAUDE.md does not name any of it yet: that is pull request 8's.

- **Copied as they are, 10 files,** each equal to the driver's by git blob: `brief-improver.md`,
  `relabel.py`, `close-views.py`, `brief-check.py`, `case-count.py`, the tests of those four scripts,
  and `specs/_short-template.md`.
- **Agents.** `track-reviewer.md` is new, without the driver's own reviewer. `implementer.md` and
  `spec-auditor.md` take the driver's rules with the kit's placeholders back; the implementer keeps
  the kit's model. A paragraph in the spec-auditor's and the track-reviewer's says their note numbers
  are the driver's and not to be looked for here. `defect-rater.md` runs at a phase's last close.
- **`agent-cases.py` runs without the driver.** The `driver` package loads only for a
  `"kind": "review"` case set, and a project without it is told so. An agent with no case file, or
  none in it, starts nothing: one line and exit 1. As copied, a missing file was a traceback.
  `improve-loop.py` stops the same way, before it clears its last run.
- **`phase-table.py`** names the Day the rehearsal split from `counted_from.rehearsal`, and none at 1.
- **`docs/outside-review.md`** cited a merge reviewer, case counts and a section of CLAUDE.md that the
  kit does not have. The counts are now said to be the driver's.
- **`specs/README.md`** gains three sections (the writer's self-check, reviewing a track's diff, kinds
  that came back), headed by a line saying their IDs and counts are the driver's; the "Red today" and
  `Assumed` rules; `found: track-reviewer`, `at:` and `catchable:`, from Day 1 unless `counted_from`
  says otherwise; the close's printed views; the relabel once a phase; at most 24 criteria a Day; a
  test-only fix as an area branch; and how the re-check shows a retired break. A sentence
  naming a list the new page does not have ("Criteria first broken at the close") is gone. Both spec
  templates have the new fields, `_template.md` with `rehearsal`, which the driver's lacks.
- **CI.** `pr-checks.yml` gains the job "A changed brief shows its case count". It needs only Python and
  git, and passes where there is no `specs/agent-cases/`. The new tests that import the dashboard's
  pipeline run in "Drift and gap move when they should", which installs numpy.
- **Checked.** The 41 test files under `tooling/` run 687 tests, 6 skipped (35 and 617 before); the
  dashboard's 748 are unchanged, 3 skipped. `starter-check.py` passes its 5 steps;
  `setup-check.py --kit` still prints 11 `ok`. Each tool ran once on the kit's empty state:
  `case-count.py` finds no brief with cases, `phase-table.py` prints a table with no column,
  `close-views.py` prints its three blocks from a one-line spec, and `agent-cases.py` and
  `improve-loop.py` say there are no cases. No agent was started: the new briefs are unmeasured here.
- **Seen failing.** As copied, three of the seven test files failed: the two on agents could not import
  `driver`, and `test_phase_table.py` failed 2 tests, its table assuming Day 12.
  `seen-red.py --base origin/main` gave a line for four files, each red because its script is not on
  `main`; it refused the other three for what their failure line held (a path to Python twice,
  "[221 chars]" once).
- `broken: an agent with no cases file is not said to have none → AssertionError: 'no known cases: there is no specs/agent-cases/rater.json' not found in 'FileNotFoundError'`
- `broken: an empty case set is counted → AssertionError: 'agent-cases: rater has no known cases: specs/agent-cases/rater.json lists none' != 'CalledProcessError'`
- `broken: a review case set goes on without the driver package → AssertionError: 'this project has no driver package' not found in 'CalledProcessError'`
- `broken: improve-loop starts on an agent with no known cases → AssertionError: SystemExit not raised`
- `broken: the phase table names Day 1 as the Day the rehearsal split → AssertionError: Lists differ: [] != ['Found after the close: evidence replay, ']`
- **Six tests are skipped here,** those on the driver's reviewer. Nothing in the kit runs that part of
  `agent-cases.py`, only the refusal to run it.
- **Mistakes of mine.** The check for the driver first came after a git call, so a project without it
  got git's error; its test caught that. Two assertions could not be recorded as a break (a shortened
  value) or could have started a real `claude` with the break in, and were rewritten first.
- **Manifest rows corrected,** 11. `defect-rater.md`, `docs/outside-review.md` and
  `test_improve_loop.py` were "as is" and needed an edit: now 168 as is and 89 with changes.
- **Left for later pull requests.** The template's `pre-push.py` box (7). CLAUDE.md still says the
  relabel runs at every close and does not name the track-reviewer, `brief-check.py` or the outside
  review; `docs/workflow.md`'s copy of the size-of-change table lacks the test-only fix (8). "A changed
  brief shows its case count" is not a required check until `setup-check.py` names it (7).
- **Open.** The kit ships no cases, so `case-count.py` checks nothing until a project writes some, and
  the two formats of cases (decision 8) are still not compared. The page's gate list does not show the
  case count; the driver's does not either.

### 148. Code size, the project's tests, the settings and the local run of CI, from the driver

Pull request 7 of item 142's order. A copy now arrives with a place for its own tests, a limit on how
large a file or function may grow, a check of its GitHub settings each week, and one command that runs
CI's checks before a push.

- **Copied as they are, 7 files,** each equal to the driver's by git blob: `file-size.py`,
  `.claude/settings.json`, and the tests `test_pr_times.py`, `test_file_size.py`,
  `test_setup_bypass.py`, `test_setup_review.py` and `test_scripts_layout.py`.
- **`tests.yml`.** The driver's job is a skeleton, "Project tests, shard 1". It passes while `specs/`
  has no Day and fails once it has one, until the project puts its test command there: otherwise a
  required "Tests" would be green over tests that never ran. "Dashboard tests" runs on every pull
  request and on `main`, out of `spec-drift-tests.yml`, and "Tests" passes only when both did.
- **`code-size.py`** without the rule about `driver/`'s imports. The list starts at 17 files and 41
  functions, all in `dashboard/` and `tooling/`. A project that brings larger files deletes the list,
  commits, and runs `--update`. The hook `file-size.py` says it after an edit; CI's "Code size stays
  within limits" refuses. "Links in the Markdown touched" is a CI job too.
- **`check-links.py`** read an unfilled `](<!-- PROJECT ... -->)` as a broken link. As a required check it
  would have refused every change to CLAUDE.md, in a copy too; such a target is no link now.
- **`setup-check.py`** asks that no one may bypass the rules, no longer for a pull request before
  merging (decision 5), and for "A track's breaks replay". **All six of the driver's own checks join
  the required ones:** plan links, the case count, `Replaces:` lines, the style check, links and code
  size. Each reports on every pull request and passes where there is nothing for it to check, so
  requiring it costs a new project nothing, and one that is not required can merge red: in the driver
  four of them were unrequired until its #374, and its #151 and #152 merged with the breaks replay red.
  `OWN` stays, empty, for a project's own.
- **`setup-check.yml`** runs it each Monday. It needs the secret `SETUP_CHECK_TOKEN` and fails without.
- **`pre-push.py`** has a line for each check of the kit's workflows, the starter check among them. The
  style command, the seen-red runner and the tracker's key are the repository's variables, read through
  `gh`; one that cannot be read is a skip that says so, not taken for unset. `PROJECT_TESTS` holds the
  project's commands. The driver's rule tests and its repeated runs under load are gone.
  `--text-only` was in `close-evidence.py` already, and the template's boxes match the script.
- **`pr-times.py`** starts at `counted_from.pr_times`, as the page's medians do, not at #435.
- **The page.** A test job is "Project tests, shard N". The dashboard's tests are a group of their own,
  run on every pull request; until now they counted as the tooling's.
- **README.md** changes only where a test reads it or beside it: the branch rule, its list of checks,
  and what `setup-check.py` looks at. The rest is pull request 8's.
- **Checked.** The 50 test files under `tooling/` run 777 tests, 6 skipped (41 and 687 before); the
  dashboard's 748 are unchanged in number, 1 skipped (3 before). `starter-check.py` passes its 5 steps.
  Each tool ran once on the kit's empty state; `pr-times.py --first 118` timed 3 pull requests.
- **Seen failing.** As copied, 5 of the 9 test files that came or changed failed, 16 failures and errors:
  what only the driver has, or a part not there yet. `seen-red.py --base` gave a line for ten test files
  and refused `test_spec_drift_stories.py`, for a value unittest shortens.
- `broken: tests.yml's skeleton passes a project that has a Day and no tests → AssertionError: Lists differ: [0, 0] != [0, 1]`
- `broken: a repository variable that cannot be read is taken for unset → AssertionError: '' is not None`
- `broken: pre-push.py leaves the project's own tests out → AssertionError: '.' != '-q'`
- `broken: any job named a shard is timed as the project's test job → AssertionError: Lists differ: ['Project tests, shard 1', 'Other tests, shard 1'] != ['Project tests, shard 1']`
- `broken: setup-check.py does not ask for the links check → AssertionError: left unrequired and not reported: Links in the Markdown touched`
- `broken: the README's rule lets administrators bypass the checks → AssertionError: False is not True`
- `broken: the file-size hook is not in the settings → AssertionError: 0 != 1 : one PostToolUse entry runs file-size.py`
- `broken: the pull request times start at the driver's #435 → AssertionError: 435 != 1`
- `broken: the page says the dashboard's tests run only on some pull requests → AssertionError: {'gap': (0, True), 'dashboard': (2, False), 'tooling': (0, False)} != {'gap': (0, True), 'dashboard': (2, True), 'tooling': (0, False)}`
- `broken: a placeholder not filled in is a broken link → AssertionError: Tuples differ: (2, ['<!--', 'gone.md']) != (1, ['gone.md'])`
- **Mistakes of mine.** Two new tests were wrong: one compared with a value its own file replaces, and
  one found `tests.yml` inside `spec-drift-tests.yml`, so it could not tell the two apart. `break.py`
  refused both, since they failed without a break. The index still held two of the source project's
  words; the starter check found them. A helper named `tests_job` was run as a test. A longer comment
  took a listed file one line past its entry; `code-size.py` found it.
- **Manifest rows corrected,** 18. `test_page_pr_times.py` and `check-links.py` were "as is" and changed
  here: 166 as is and 91 with changes.
- **Left for pull request 8.** README.md says the kit has no workflow for the project's tests, and does
  not name `PROJECT_TESTS`, `SETUP_CHECK_TOKEN`, how to start the size list, or `pre-push.py`.
  CLAUDE.md's "Before pushing" does not name `pre-push.py` or the size limits.
- **Open.** The kit's own settings do not meet the new rule: `setup-check.py --kit` fails 8 of its 20
  items, seven of them new (administrators may bypass, six checks not required) and
  `TRACK_RED_RUNNER`, unset before too. The weekly run fails until the secret is there. From the merge
  on, `publish-counts.py` finds `pr-times.py` and times this repository's last 50 pull requests. The
  page's gate list does not show links, code size or the case count.

### 149. The documents: principles, procedure, the drawings and the instrument-auditor, from the driver

Pull request 8 of item 142's order, the last. The tools of items 143 to 148 are now named where a
session reads them. No script, test or workflow changes.

- **`CLAUDE.md`** opens with the driver's five principles and keeps the working order; the detail of
  each step is in the new `docs/procedure.md`, read when the step comes up. It now names the
  track-reviewer and `brief-check.py`, the spec-auditor's recheck, the relabel at a phase's last close
  only, `phase-table.py` and the outside review at step 6, agents with cases, a light area PR, what
  may open while a Day is open, and `pre-push.py --skip-tests` with the size limits. The merge gate is
  stated as decision 5 has it. The kit's placeholders are back.
- **One rule changes for a copied project:** no pull request takes a full local test run. The related
  tests run here and the whole suite in CI, as in the driver.
- **Whose numbers they are.** `CLAUDE.md` and `docs/procedure.md` say once, at the top, that IDs, pull
  request numbers and counts are the driver's where no project is named. The driver's agent counts
  (30 of 44, 14 of 21) stay as its evidence; the kit ships no cases, so here the agents are unmeasured.
- **Left out of `docs/procedure.md`:** the driver's test runner, its rule tests, its merge reviewer and
  the audit swarm it tried and removed.
- **`docs/workflow.md`, `docs/architecture.md`, `docs/end-to-end.md`.** The first is the driver's with
  the placeholders back, no model named for the implementer, and the test-only fix on the area rung.
  The second is the kit's, brought up to date. The third is new here, without the driver, its reviewer
  and its parked issues; it named `dashboard.js` and `dashboard.css`, which the page no longer has.
- **`README.md`:** where the project's tests go (`tests.yml` and `PROJECT_TESTS`), the fields `abilities`,
  `test_groups` and `counted_from`, how a project with large files starts `code-size.json`,
  `SETUP_CHECK_TOKEN`, `pre-push.py`, and three more agents in the table of controls. It said
  `test_count` is absent; the kit has shipped it since the dashboard came in. The session prompt no
  longer asks for a full test run.
- **`specs/README.md`:** one sentence. The rehearsal before a closing PR is the text-only one; the whole
  replay is CI's.
- **`instrument-auditor.md`** is new. The page's address is a placeholder and an argument of its script.
- **Its script did not run on this page.** The page, as the driver has it at the tag too, draws every graph
  anew, some with the old graph folded under it and three (3 to 5, 8 and 9) without. The script waited for a button inside a closed fold, stopped,
  and wrote no `views.txt`; it also looked for `#where`, now `#whr`, and pictured none of the new
  drawings. It now opens the folds around a view and pictures each section as drawn, and the table of
  views names what is there.
- **`SOURCE.md`** has a section for v3 and says which six copied files item 145 removed.
- **Checked.** The suites give the baseline's counts: `dashboard/tests/` 748 tests, 1 skipped; the 50 test
  files under `tooling/` 777, 6 skipped. `starter-check.py` passes its 5 steps. The links of every Markdown file touched
  resolve. All 21 diagrams of the three drawings were drawn by Mermaid 11 without an error. The
  auditor's script ran on the example page: 60 views, and the one it did not
  find is a fold the page hides while it is empty.
- `broken: none → documents and an agent's brief only: no check is added or changed`
- **Not checked.** The instrument-auditor itself was not started, only its script, and on example data.
  Nothing in CI runs that script, so a change to the page can break it again unseen.
- **Found by the track-reviewer,** nine, all fixed here: two rules that disagreed with another document
  (the rehearsal, the session prompt's full test run), a false line on when "Frozen files" is active,
  the diagrams of a track without the track-reviewer, a placeholder and two small rules lost in the
  move, and two wrong statements in this item.
- **Mistakes of mine.** One tooling test failed in the parallel run, two test files meeting on
  `break.py`'s lock in one checkout; it passes alone. The first try at the example page used a clone with the kit's whole history,
  and was stopped after several minutes; a copy with one commit builds in seconds.
- **Manifest rows corrected,** 5, in their words only: still 166 as is and 91 with changes. With this,
  every row marked for the kit has arrived.
- **Open, for the maintainer.** The tag `kit-v3` waits for their word after the merge. The settings and the
  secret of item 148 are still to be made.

### 150. Three tests that failed in a copy, found by the dry run of the woordjes copy

A project started from the kit deletes `kit/` and writes its own README. Three tests read one or the
other and failed there, which turned the copy's required "Dashboard metric tests gate" red.

- **The README's rule for `main`** (`test_the_readme_rule_requires_the_same_checks` in
  `test_setup_check.py`, `test_the_kit_rule_lets_no_one_bypass` in `test_setup_required.py`): skipped
  when `kit/SOURCE.md` is absent. In the kit both run as before. The sign is a tracked file, not the
  folder: an ignored `__pycache__` can keep `kit/` in place after its files are deleted.
- **`test_every_script_a_workflow_runs_is_there`** (`test_pre_push.py`): without that file, a
  script under `kit/` may be missing, but only when its step's `if:` asks
  `hashFiles('<that script>') != ''`. In the kit a missing script still fails the test.
- **Not covered.** Were `kit/SOURCE.md` removed or renamed in the kit itself, all three would go quiet there. CI does not run the tooling tests in a copy: `starter-check.py` builds one and does not
  start them, so the next test that leans on `kit/` or the kit's README is again found by hand.
