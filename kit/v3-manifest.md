# Kit v3: file manifest

Each file of the driver's `tooling/`, `dashboard/`, `.claude/`, `.github/`, `docs/` and
`specs/README.md` at its tag `dashboard-v3` (`50a4f50`), against the kit at its tag `kit-v2`
(`bddfbb7`), by content with line endings normalised. The driver (`agentic-workflow-driver`) was
started from the kit at `393dda6`; the kit has since gained only #113 and #114. Decisions and the
order of the pull requests: [CHANGES.md](CHANGES.md), item 142.

Treatments:

- **as is**: copied unchanged, and checked by hash against the tag in the pull request that brings
  it. The driver's note and pull request numbers in it ("D08.67", "#374") stay as written: they
  are the driver's, not the kit's (decision 3).
- **with changes**: copied, then edited as the row says. Line numbers are the driver's file at the
  tag.
- **stays**: the driver's own; not copied.

"Kit's file" is the kit's file of the same name at `kit-v2`, where it has one. "PR" is the pull
request of item 142's order that brings the file; several numbers mean the file reaches the
driver's content in steps, each part with the tool it names, and "4, 5" means it arrives in 4 with
what its tests need to pass and gets the rest of its edits in 5.

| Part | Files | As is | With changes | Stays |
|---|---|---|---|---|
| agents, CI, docs, spec rules | 57 | 5 | 22 | 30 |
| dashboard/ build, tests, top level | 93 | 59 | 34 | 0 |
| dashboard/page/ | 50 | 37 | 10 | 3 |
| tooling/ | 95 | 65 | 25 | 5 |
| all | 295 | 166 | 91 | 38 |

How it was made, and what it rests on:

- Every file was measured against the kit's (lines, lines differing, mentions of the driver), then
  read by one of four readers with a fresh context. Their main claims were checked again by grep.
- Not every file was read in full: the stylesheets were searched, not read; several large modules
  and tests were read at their constants, docstrings and the lines cited. "As is" for those rests
  on finding no name or threshold of the driver's.
- One reader built the driver's dashboard in a scratch project (the kit's tree with the driver's
  `dashboard/` and `tooling/`, no day specs): `--out` and `--build` exited 0 and drew the example
  page. Of the 25 dashboard test modules run there, 11 tests in 8 files failed, each for reading
  the driver's own files; those files are "with changes" below. The other tests were not run.
- So the pull request that brings a file checks it again, and corrects its row here when the row
  is wrong.

Not in the table:

- The driver's `driver/` package, `run-steps.py`, day specs and `specs/` data stay the driver's.
  The kit ships its own empty `specs/fixes.json`, `specs/plan/` and `specs/agent-cases/` where a
  tool needs them.
- `CLAUDE.md`, `README.md`, `AGENTS.md`, the spec templates, `.flake8` and `.gitignore` are the
  kit's own and are edited by hand in the pull request that brings the rule or tool they name.
- The kit's files the new dashboard replaces or that test the old page: `scripts/spec-drift.py`,
  `docs/dashboard/`, `kit/compare-page.py`, `kit/page/` (retired in PR 4) and
  `kit/starter-check.py` (reworked in PR 4).

| File | Kit's file | Treatment | PR | What it is, and what changes |
|---|---|---|---|---|
| `.claude/agents/agentic-engineering-auditor.md` | `.claude/agents/agentic-engineering-auditor.md` | with changes | 2, 4, 8 | placeholders back at :3, :18, :24; "on a smaller model" restored (:29); in PR 4 the counts it reads are on the `dashboard-data` branch (:35) |
| `.claude/agents/architecture-auditor.md` | `.claude/agents/architecture-auditor.md` | with changes | 2, 8 | placeholders back at :3, :18, :28-30 |
| `.claude/agents/brief-improver.md` | none | as is | 6 | new; drafts one change to an agent's brief, started by `improve-loop.py` |
| `.claude/agents/defect-rater.md` | `.claude/agents/defect-rater.md` | with changes | 6 | the kit's own, not the driver's, which differs only in the old `scripts/` path: it runs at a phase's last close, and its file has lost `at:` and `catchable:` too |
| `.claude/agents/implementer.md` | `.claude/agents/implementer.md` | with changes | 6 | general: replayable tests, tests first with `seen-red.py --expect` (:30-51); placeholders back at :5 (the kit keeps its own model), :27-28, :55, :61, :74; `driver/tests/` out at :44 |
| `.claude/agents/instrument-auditor.md` | none | with changes | 8 | new; the page's URL is a placeholder and the script's second argument; the clone's URL comes from `origin`; it says what it needs (Playwright, Edge) and that a new project's views may be empty |
| `.claude/agents/plan-auditor.md` | `.claude/agents/plan-auditor.md` | as is | 2 | paths only |
| `.claude/agents/security-ops-auditor.md` | `.claude/agents/security-ops-auditor.md` | with changes | 2, 8 | placeholders back at :3, :18, :27, :30-32, :41, :43 |
| `.claude/agents/spec-auditor.md` | `.claude/agents/spec-auditor.md` | with changes | 6 | general: the recheck (:20-25), checks 8 to 14 (:70-164), report sections (:192-204); placeholders back at :30-31, :64, :144; the driver's Days at :126, :137, :162; one paragraph says the note numbers are the driver's |
| `.claude/agents/track-reviewer.md` | none | with changes | 6 | new; reads a track's brief and its diff from a fresh context; the driver's own reviewer (:12-15) and `ContractTest` (:57) come out; one paragraph says the note numbers are the driver's |
| `.claude/settings.json` | `.claude/settings.json` | as is | 2, 3, 4, 7 | in steps: paths, then four more hooks (session size, publishing counts at a session's start and end, file size), each with its script |
| `.github/pull_request_template.md` | `.github/pull_request_template.md` | with changes | 5 | general: user story, evidence, where to look, defects, a self-check in five groups; the ability list (:14) and Contract impact (:74-77) are placeholders; it names `pre-push.py`, `brief-check.py`, the track-reviewer, `agent-cases.py` and `close-views.py`, which arrive in 6 and 7 |
| `.github/workflows/README.md` | `.github/workflows/README.md` | as is | - | identical: nothing to bring |
| `.github/workflows/dashboard.yml` | `.github/workflows/dashboard.yml` | with changes | 4 | general: the `dashboard-data` header, timeouts; wording at :7 and :34 |
| `.github/workflows/evidence.yml` | `.github/workflows/evidence.yml` | as is | 2 | paths and a 30-minute timeout |
| `.github/workflows/pr-checks.yml` | `.github/workflows/pr-checks.yml` | with changes | 2 to 7 | in steps: four new jobs (case count, plan links, links, code size) and the lost-asserts step, each with its tool; in PR 3 also the nine 15-minute timeouts, numpy for the holds' parser and the requirements install before the seen-red run; comments at :48, :177, :279-280; in PR 4 the plan-links job; in PR 5 "## User story" among the sections a description must have |
| `.github/workflows/recheck.yml` | none | with changes | 4 | new; re-runs the breaks of criteria in force after each merge; as copied it failed after every merge where the branch holds no rows (`replay-history.py` exits 2 asking for `--since`): the kit's says so in a notice and re-checks nothing until the history is started by hand |
| `.github/workflows/setup-check.yml` | none | with changes | 7 | new; weekly; the header names the README, not `docs/kit.md`; runs with `--kit` where `kit/` is; needs the secret `SETUP_CHECK_TOKEN` |
| `.github/workflows/spec-drift-tests.yml` | `.github/workflows/spec-drift-tests.yml` | with changes | 2, 4, 7 | the kit's `starter` job, which the driver removed, stays, with `kit/starter-check.py` reworked for the new page; the dashboard's tests ran in this workflow's required job until `tests.yml` arrived (7); the path filter names the new page, the pipeline and the files the tests read, and equals `pre-push.py`'s; a time limit on each job; no `requirements.txt` |
| `.github/workflows/tests.yml` | none | with changes | 7 | new; the project's own CI: the driver's job (:20-40) becomes a skeleton, one shard, that fails once `specs/` has a Day; the dashboard's job stays, without the style check, and the gate; moved from PR 4 to 7, where item 142's order has it, with `pre-push.py`, `pr-times.py` and `setup-check.py`, which name its jobs; until then `spec-drift-tests.yml` runs the dashboard's tests |
| `.github/workflows/track-breaks.yml` | none | with changes | 3 | new; runs `track-breaks.py` on every pull request; the kit installs numpy itself, which the driver's root `requirements.txt` names and the kit has no such file for |
| `dashboard/README.md` | none | as is | 4 | new; the index of the build's modules |
| `dashboard/__init__.py` | none | as is | 4 | new; empty |
| `dashboard/build/dashboard-reconcile.py` | none | as is | 4 | new; recounts the page's figures from spec-drift.json; needs node |
| `dashboard/build/demo-data.py` | `scripts/demo-data.py` | with changes | 4, 5, 7 | the kit's, grown; when the gap tests run; the example project is a driven one: `driver_runs()` (:321-368), the driver's abilities (:211-223) |
| `dashboard/build/demo_pr_times.py` | none | with changes | 4, 5, 7 | new; the job name "Driver tests, shard 1" (:21) is "Project tests, shard 1" |
| `dashboard/build/pipeline/__init__.py` | none | as is | 4 | new; puts the pipeline's folders on the path |
| `dashboard/build/pipeline/build/spec_drift_page.py` | none | with changes | 4, 5, 7 | new; fills the page; `ABILITIES` (:196-204) is the project file's `abilities`; of `TEST_GROUPS` (:316-326) the project's own are its `test_groups` (`tests/` where it names none) and the kit's stay in the code, three since 7: the dashboard's tests run in `tests.yml`, apart from the tooling's; a pull request with no ability is no problem where the project names none |
| `dashboard/build/pipeline/contract.json` | none | as is | 4 | new; one entry per key of spec-drift.json, checked by `test_data_contract.py` |
| `dashboard/build/pipeline/counts/spec_drift_metrics.py` | none | with changes | 4, 5 | `SPLIT_FROM = 12`, `PR_LAYERS_FROM = 16` (:732-733) become settings that default to Day 1 |
| `dashboard/build/pipeline/counts/spec_drift_never_found.py` | none | with changes | 4, 5 | `TRACK_REVIEWER_FROM = 13`, `CATCHABLE_FROM = 16` (:13-14) |
| `dashboard/build/pipeline/counts/spec_drift_score.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_actogram.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_budget.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_cell.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_common.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_criterion_states.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_gel.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_gene.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_learning.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_merge_graph.py` | none | with changes | 4, 5 | new; one view or count of the page; in PR 5 it counts the tests of the project's own groups (`own_tests`), which the page set beside the tests the criteria name, where the driver's read the `driver` group |
| `dashboard/build/pipeline/counts/spec_drift_view_needs_attention.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_one_day.py` | none | with changes | 4, 5 | `ONE_DAY_FROM`, `ONE_DAY_SPLIT` (:12, :16) |
| `dashboard/build/pipeline/counts/spec_drift_view_pr_times.py` | none | with changes | 4, 5, 7 | `FROM = 437` (:11) is `counted_from.pr_times`; the job pattern (:14) is "Project tests, shard N", the kit's job in `tests.yml`; "rows start at #435" (:29) is gone |
| `dashboard/build/pipeline/counts/spec_drift_view_proofreading.py` | none | with changes | 4, 5 | `PRF_FROM` (:12) and the Day wording (:29, :40-49, :58-65) |
| `dashboard/build/pipeline/counts/spec_drift_view_protein.py` | none | with changes | 4, 5 | `RUN_USE` (:15-21) is each ability's own `run_use` in the project file |
| `dashboard/build/pipeline/counts/spec_drift_view_reading.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_reflex.py` | none | with changes | 4, 5 | new; graph 11, the driver's steps: empty, with its reason, where no driver ran (decision 2); in PR 5 the reason no longer asks for `driver-runs.json`: "no driver has run this project" |
| `dashboard/build/pipeline/counts/spec_drift_view_rewrites.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_rings.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_view_where_ring.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/counts/spec_drift_views.py` | none | as is | 4 | new; one view or count of the page |
| `dashboard/build/pipeline/sources/spec_drift_common.py` | none | with changes | 4, 5 | `project_config()` reads `counted_from`, `abilities` and `test_groups`; `DATA_FILES` (:163-164) keeps driver-runs.json, and `OPTIONAL_DATA` names it as one a project may never hold |
| `dashboard/build/pipeline/sources/spec_drift_data.py` | none | with changes | 4, 5 | new; reads the repository for the build; in PR 5 a file in `OPTIONAL_DATA` (`driver-runs.json`) is not listed as missing from the data branch |
| `dashboard/build/pipeline/sources/spec_drift_files.py` | none | as is | 4 | new; reads the repository for the build |
| `dashboard/build/pipeline/sources/spec_drift_git.py` | none | as is | 4 | new; reads the repository for the build |
| `dashboard/build/pipeline/sources/spec_drift_handoffs.py` | none | as is | 4 | new; reads the repository for the build |
| `dashboard/build/pipeline/sources/spec_drift_plan.py` | none | with changes | 4, 5 | reads the backfill `plan-links.py` names; `REFERENCE` (:24), the driver's first commit, is gone with the `reference` field, which the page never read |
| `dashboard/build/pipeline/sources/spec_drift_specs.py` | none | as is | 4 | new; reads the repository for the build |
| `dashboard/build/publish-counts.py` | none | with changes | 4, 5 | new; pushes the counts to `dashboard-data`; it always runs the driver's counter (:41-46), which becomes optional; done in PR 4 for both optional counters: a script that is not there is not run and nothing is said of it; the docstring (:17-19) still describes the driver's log |
| `dashboard/build/spec-drift.py` | `scripts/spec-drift.py` | with changes | 4, 5 | the kit's 1,776 lines, here 360 over the pipeline; :272 lists `driver/tests/` |
| `dashboard/config.json` | `spec-drift.config.json` | with changes | 2, 4, 5 | the kit's `spec-drift.config.json` at its new place, with `test_count` (PR 4); `frozen` (:9) stays `[]`; in PR 5 `counted_from` (`{}`: every count from Day 1) and `abilities` (`[]`); `test_groups` is left out, so `tests/` is the project's one group |
| `dashboard/page/css/actogram.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/base.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/budget.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/cell.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/files.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/foot.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/gel-protein.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/gene.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/graphs.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/growth-rings.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/header.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/merge.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/next-stop.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/old-problems.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/one-day.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/plan.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/proofreading.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/reading.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/reflex.css` | none | as is | 4 | new; graph 11's styles (decision 2) |
| `dashboard/page/css/rewrites.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/sieve.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/timeline.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/where-ring.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/css/yardsticks.css` | none | as is | 4 | new; styles of the page |
| `dashboard/page/file-stations.json` | none | with changes | 4, 5 | the workflow's groups stay; the driver's three app groups (:30-35) are one, `src/`, for a project to rename; `driver/tests/` (:20-21), `test-parallel` (:23) and `docs/trial/` (:47) are out; the rows of tools that arrive in 6 to 8 stay |
| `dashboard/page/fix-stations.json` | none | stays | - | the driver's fix PRs; the kit ships its own with `"stations": {}` (PR 4) |
| `dashboard/page/index.html` | `docs/dashboard/index.html` | with changes | 4, 5 | replaces the kit's 325-line page; about 20 spots of the driver's text: the h1 (:46), "The kit" (:52), the ladder (:146, :297), :911, :930, :1231-1262, :1293, :1297, :1354, :1455, the footer (:1466) |
| `dashboard/page/js/actogram.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/boot.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/budget.js` | none | with changes | 4, 5 | "the maintainer pays a flat subscription" (:108, :170) |
| `dashboard/page/js/cell.js` | none | with changes | 4, 5 | "from Day 16" (:103, :105) |
| `dashboard/page/js/common.js` | none | with changes | 4, 5, 7 | `PIPE` (:46-91), what the two test workflows run in it, `HOOKS`, `PHASE_END`, `YARD_HINT`: Day numbers, Jira, ruff, workflow names |
| `dashboard/page/js/draw-helpers.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/draw.js` | none | with changes | 4, 5 | the level cards (:308-317), the link to the tag `dashboard-v1` (:540-542) |
| `dashboard/page/js/files.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/gel-protein.js` | none | with changes | 4, 5 | "the kit, a person driving every step" (:43-44, :50, :79, :113), levels (:147-166) |
| `dashboard/page/js/gene.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/growth-rings.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/merge.js` | none | with changes | 4, 5 | `inventory.driver` and "driver tests" (:307) |
| `dashboard/page/js/model.js` | none | with changes | 4, 5 | the level cards (:310-324), the Day 6 and 7 note (:243-244), the kit-baseline wording (:224, :247-257), `notMeasured` (:953-956) |
| `dashboard/page/js/one-day.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/plan.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/proofreading.js` | none | with changes | 4, 5 | "counted only from Day 12" (:248) |
| `dashboard/page/js/reading.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/reflex.js` | none | as is | 4 | new; draws graph 11 (decision 2) |
| `dashboard/page/js/rewrites.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/theme.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/js/where-ring.js` | none | as is | 4 | new; draws from the page's data, with nothing of the driver's |
| `dashboard/page/plain-promises.json` | none | stays | - | plain sentences for the driver's criteria; the kit ships `{}` (PR 4) |
| `dashboard/page/user-stories.json` | none | stays | - | the driver's PR stories; the kit ships `{}` (PR 4) |
| `dashboard/tests/__init__.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/page_harness.py` | none | with changes | 4, 5 | new; builds its own fixtures; graph 11's eyebrow (:265) follows the page |
| `dashboard/tests/dashboard_page/test_page_actogram.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_cell.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_costs_rings.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_draw_theme.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_files.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_gel_protein.py` | none | with changes | 4, 5 | new; builds its own fixtures; in PR 5 a test of a project that names no ability |
| `dashboard/tests/dashboard_page/test_page_model.py` | none | with changes | 4, 5 | new; builds its own fixtures; seven assertions follow the page's words (the baseline, the ladder, the cost row, the style command) |
| `dashboard/tests/dashboard_page/test_page_one_day.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_page/test_page_pr_times.py` | none | with changes | 4, 7 | new; its fixture's job name (:34) is the kit's |
| `dashboard/tests/dashboard_page/test_page_rewrites.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/dashboard_views_common.py` | none | with changes | 4, 5 | new; builds its own fixtures; in PR 5 `late()`, which sets a later starting Day for a test, and `run_use` on the protein fixture's abilities |
| `dashboard/tests/test_build_layout.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_dashboard_css.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_dashboard_files.py` | none | with changes | 4, 5 | uses the real `file-stations.json` (:75); its fixtures name `driver/` (:145) |
| `dashboard/tests/test_dashboard_gap.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_dashboard_page.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_dashboard_words.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_data_contract.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_demo_data.py` | `scripts/test_demo_data.py` | with changes | 4, 5 | the kit's, grown; loads `driver-runs.py` (:144-165); in PR 4 that comparison is skipped where the counter is not |
| `dashboard/tests/test_publish_counts.py` | none | with changes | 4, 5 | follows the optional driver counter (:129); in PR 4 a test that an absent counter is not run |
| `dashboard/tests/test_spec_drift.py` | `scripts/test_spec_drift.py` | as is | 4 | the kit's, split and grown; builds its own repositories |
| `dashboard/tests/test_spec_drift_data_branch.py` | none | with changes | 4, 5 | new; builds its own fixtures; follows the optional `driver-runs.json` |
| `dashboard/tests/test_spec_drift_defects.py` | none | with changes | 4, 5 | opens the driver's `specs/agent-cases/` files (:267-272) and pins 16 cases (:288); in PR 4 the case sets are read where they exist and none is pinned; the `(16, 16)` thresholds (:288) wait for 5 |
| `dashboard/tests/test_spec_drift_evidence.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_freeze.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_gh_list.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_handoffs.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_notebook.py` | none | with changes | 4 | asserts the driver's Day 1 to 6 figures from its notebook (:91-104); done in PR 4: the notebook on `main` reads with no problem, whatever Days it has measured |
| `dashboard/tests/test_spec_drift_plan.py` | none | with changes | 4 | new; builds its own fixtures, and sets the Day 11 threshold and backfill itself, since `plan-links.py` starts at Day 1 in the kit |
| `dashboard/tests/test_spec_drift_project.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_roadmap.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_score.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_speed.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_spec_drift_stories.py` | none | with changes | 4, 5, 7 | the groups of tests are three (7); wants 62 plain promises (:49-63) and 29 stories (:211-222); in PR 4 neither count is pinned, and the template test is skipped until the template has its Ability: line (5) |
| `dashboard/tests/test_spec_drift_view_cell.py` | none | as is | 4 | new; opens `specs/fixes.json` and `dashboard/page/fix-stations.json` (:82-90): passes unchanged on the kit's empty ones |
| `dashboard/tests/test_views_actogram.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_budget_rings.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_citations.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_gel_protein.py` | none | as is | 4 | new; follows the abilities through the fixture in `dashboard_views_common.py` |
| `dashboard/tests/test_views_gene.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_learning.py` | none | as is | 4 | new; opens `specs/fixes.json` and the day specs (:244-254): passes unchanged on the kit's empty record |
| `dashboard/tests/test_views_merge.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_needs.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_one_day.py` | none | with changes | 4, 5 | its fixtures are built on Day 16 (:11-56) |
| `dashboard/tests/test_views_pr_times.py` | none | with changes | 4, 5, 7 | reads `tests.yml` for the driver's job (:173-178); rows numbered from 437; the two tests that read `tests.yml` and `pr-times.py` were skipped from PR 4 until those arrived (7) |
| `dashboard/tests/test_views_proofreading.py` | none | with changes | 4, 5 | follows the Day wording |
| `dashboard/tests/test_views_recount.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_reflex.py` | none | with changes | 4, 5 | new; follows graph 11 (decision 2) and its reason where no driver ran |
| `dashboard/tests/test_views_rewrites.py` | none | as is | 4 | new; builds its own fixtures |
| `dashboard/tests/test_views_ring_reading.py` | none | as is | 4 | new; builds its own fixtures |
| `docs/architecture.md` | `docs/architecture.md` | with changes | 8 | the kit's file kept and brought up to date: the track-reviewer, the by-hand agents, `dashboard-data`, `recheck.yml`, nine more CI checks, the relabel at a phase's last close, the page's nine questions |
| `docs/container.md` | none | stays | - | the driver's product documentation |
| `docs/end-to-end.md` | none | with changes | 8 | new; the driver, its reviewer, parking and its run counts are out of the picture, and a line says a driver is optional |
| docs/images/* (4 files) | none | stays | - | the driver's logo and README picture |
| `docs/in-pictures.md` | none | stays | - | the finished driver, in pictures |
| `docs/kit.md` | none | stays | - | the kit's README as at `393dda6`; its ten general edits are ported into `README.md` by hand (PR 8) |
| `docs/lab-notebook.md` | `docs/lab-notebook.md` | stays | - | the driver's record; the kit keeps its skeleton |
| `docs/outside-review.md` | none | with changes | 6 | new; once a phase, three merged PRs for an outside model; the driver's merge reviewer, its case counts and CLAUDE.md's "Five principles" (:5-7) are said to be the driver's or come out |
| `docs/procedure.md` | none | with changes | 8 | new; "Before pushing" rewritten for `pre-push.py` as the kit has it; the audit swarm, `test-parallel.py` and the driver's reviewer are out; its IDs and times are said to be the driver's; three placeholders |
| docs/trial/* (22 files) | none | stays | - | records of the driver's runs on bearing |
| `docs/workflow.md` | `docs/workflow.md` | with changes | 8 | the driver's, with the placeholders back, no model named for the implementer, and the test-only fix on the area rung |
| `specs/README.md` | `specs/README.md` | with changes | 3 to 6 | in steps: three new sections and about fifteen rules, each with its tool; placeholders back at :224, :233, :509-532; the Day thresholds reworded |
| `tooling/README.md` | none | with changes | 7 | the index of the tools; the rows for files that stay come out, the driver's PR and hold references (:3-16), and two of the source project's words |
| `tooling/agents/agent-cases.py` | none | with changes | 6 | new; counts an agent on known cases; the imports of `driver.review` and `driver.settings` (:58-59) load only for a `"kind": "review"` case set; an agent with no case file, or no case in it, starts nothing and exits 1 |
| `tooling/agents/improve-loop.py` | none | with changes | 6 | new; drafts a brief change from an agent's misses; the docstring example (:4) named the driver's reviewer; stops on an agent with no known cases before it clears the last run |
| `tooling/breaks/break-lines.py` | none | as is | 3 | new; prints or checks a PR's `manifest:` and `broken:` lines from the record |
| `tooling/breaks/break.py` | `scripts/break.py` | as is | 3 | the kit's, grown: `--record`, `--retire`, `--restore`, `--take-reports`, `--replay`, a two-run stability check |
| `tooling/breaks/seen-red.py` | `scripts/seen-red.py` | with changes | 3 | the kit's, grown: `--expect` and two refusals; `TESTS` (:48) and the docstring (:8) name `driver/tests`, which comes out; `dashboard/tests`, `tooling/tests` and a test beside its script stay |
| `tooling/breaks/track-breaks.py` | none | as is | 3 | new; replays a track PR's breaks on the PR's code |
| `tooling/breaks/track-red.py` | `scripts/track-red.py` | with changes | 3 | the kit's; unittest discovery also takes `driver/tests` (:59), which comes out, and no longer fails where there is no `tests/`, which stays |
| `tooling/close/close-evidence.py` | `scripts/close-evidence.py` | as is | 3 | the kit's, grown: `--text-only`, `--new-needs-break`, `--no-breaks` |
| `tooling/close/close-views.py` | none | as is | 6 | new; prints the close's three defect views; imports the dashboard's pipeline |
| `tooling/close/evidence.py` | `scripts/evidence.py` | as is | 3 | the kit's, grown: `--criterion`, `--new-needs-break`, `--no-breaks`, moved test folders through the path map |
| `tooling/close/phase-table.py` | none | with changes | 6 | new; prints the phase-end table; `NOTE` (:21) said "Before Day 12": the Day is `counted_from.rehearsal`'s, and left out at 1 |
| `tooling/close/relabel.py` | `scripts/relabel.py` | as is | 6 | the kit's, grown: `at:` and `catchable:`, per-Day counts; `driver reviewer` stays a `found:` value (decision 2) |
| `tooling/counts/driver-runs.py` | none | stays | - | counts the driver's run log; imports the `driver` package (:50-51) |
| `tooling/counts/infra-summary.py` | `scripts/infra-summary.py` | as is | 2 | identical |
| `tooling/counts/pr-times.py` | none | with changes | 7 | new; times each merged PR; `FIRST = 435` (:30) is `counted_from.pr_times` |
| `tooling/counts/replay-history.py` | none | with changes | 4 | new; re-runs the breaks of criteria in force at each merge; `READS` (:88) loses `driver`, `hooks`, `rules` and `run-steps.py`, and a project adds the folders its code is in; the live-only state (:31) is for any variable ending in LIVE_CLI, the driver's `DRIVER_LIVE_CLI` among them |
| `tooling/gates/brief-check.py` | none | as is | 6 | new; checks the names and paths a brief gives against the tree |
| `tooling/gates/case-count.py` | none | as is | 6 | new; a PR that edits a brief with cases must show its count |
| `tooling/gates/check-links.py` | `scripts/check-links.py` | with changes | 2, 7 | paths; a target that is a `<!-- PROJECT` placeholder is no link (7) |
| `tooling/gates/code-size.json` | none | with changes | 7 | regenerated with `code-size.py --update` once the files have landed |
| `tooling/gates/code-size.py` | none | with changes | 7 | new; size limits with a shrinking exception list; the layering rule (:18, :84, :123-124) is about `driver/` and comes out; how a project with files already over a limit starts its list |
| `tooling/gates/criteria-wording.py` | `scripts/criteria-wording.py` | as is | 2 | paths only |
| `tooling/gates/invariants.py` | `scripts/invariants.py` | as is | 3 | the kit's, grown: freezes from ticked `hold` criteria, moved frozen paths |
| `tooling/gates/lost-asserts.py` | none | as is | 3 | new; warns on a removed test or assert, never fails |
| `tooling/gates/plan-links.py` | none | with changes | 4, 5 | new; checks `Plan:` lines against `specs/plan/promises.json`; `PLAN_LINES_FROM` (:51-52) is the project file's `counted_from.plan_lines`, Day 1 where it names none; the backfill is named after the Days before it (`links-days-01-NN.json`) and read only where there is such a Day |
| `tooling/gates/pr-names.py` | `scripts/pr-names.py` | as is | 2 | paths only |
| `tooling/gates/pre-push.py` | none | with changes | 7 | new; runs every CI check locally; `RULE_TESTS` (:63-64), the "Tests" line, ruff and `--runner unittest` are the driver's, and its lines must match the kit's workflows: `PROJECT_TESTS`, the repository variables read through `gh`, and a line for the starter check |
| `tooling/gates/service-wiring.py` | `scripts/service-wiring.py` | as is | 2 | paths only |
| `tooling/gates/test-parallel.py` | none | stays | - | the driver's own test runner: its folder (:41) and timings |
| `tooling/guards/README.md` | none | with changes | 3, 7 | the index of the guards; line 4 cites the driver's move PR; the `file-size.py` row (:15) waits for its script |
| `tooling/guards/auditor-guard.py` | `scripts/auditor-guard.py` | as is | 3 | the kit's, grown: wrappers, a fetch into another clone, a content hash at stop; two more agents named |
| `tooling/guards/cap-output.py` | `scripts/cap-output.py` | as is | 2 | paths only |
| `tooling/guards/file-size.py` | none | as is | 7 | new; warns when an edited file is over its limit; needs `code-size.py` |
| `tooling/guards/read-guard.py` | `scripts/read-guard.py` | as is | 2 | paths only |
| `tooling/guards/refusal_log.py` | `scripts/refusal_log.py` | as is | 3 | the kit's; the root is two levels up, and the counts go to the data branch |
| `tooling/guards/session-size.py` | none | as is | 3 | new; warns at 150k of context, never blocks |
| `tooling/guards/step-guard.py` | `scripts/step-guard.py` | as is | 3 | the kit's, grown: one marker per session, more git and gh forms, a 30-day clean-up |
| `tooling/path-map.json` | none | with changes | 3 | the driver's 293 moves and 11 splits do not transfer; the kit ships `{"moves": [], "splits": []}` |
| `tooling/path_map.py` | none | as is | 3 | new; reads a path an old record names at its new place |
| `tooling/start/behaviour-index.py` | `scripts/behaviour-index.py` | as is | 2 | paths only |
| `tooling/start/setup-check.py` | `scripts/setup-check.py` | with changes | 7 | the kit's, grown: the no-bypass line, "A track's breaks replay"; `OWN` (:42-51) is the driver's list: all six join `REQUIRED`, and `OWN` is empty, for a project's own |
| `tooling/start/test_setup_check.py` | `scripts/test_setup_check.py` | with changes | 7 | follows `setup-check.py`; reads the kit's rule from `docs/kit.md` (:210), which is `README.md` here |
| `tooling/test_token_usage.py` | `scripts/test_token_usage.py` | as is | 4 | the kit's, with 255 more lines of tests; stays beside `token-usage.py` |
| `tooling/tests/agents/test_agent_cases.py` | none | with changes | 6 | follows `agent-cases.py`; the six driver-reviewer tests (:241-372) are skipped where there is no `driver` package; three new tests of an agent with no cases |
| `tooling/tests/agents/test_improve_loop.py` | none | with changes | 6 | follows `improve-loop.py`: its fixtures' case sets were empty, which now stops the script; one new test |
| `tooling/tests/breaks/test_break.py` | `scripts/test_break.py` | as is | 3 | follows `break.py` |
| `tooling/tests/breaks/test_break_lines.py` | none | as is | 3 | follows `break-lines.py` |
| `tooling/tests/breaks/test_seen_red.py` | `scripts/test_seen_red.py` | as is | 3 | follows `seen-red.py` |
| `tooling/tests/breaks/test_track_breaks.py` | none | as is | 3 | follows `track-breaks.py` |
| `tooling/tests/breaks/test_track_red.py` | `scripts/test_track_red.py` | as is | 2 | paths only: equal to the driver's since the layout move |
| `tooling/tests/close/test_close_evidence.py` | `scripts/test_close_evidence.py` | as is | 3 | follows `close-evidence.py` |
| `tooling/tests/close/test_close_views.py` | none | as is | 6 | follows `close-views.py` |
| `tooling/tests/close/test_evidence.py` | `scripts/test_evidence.py` | as is | 3 | follows `evidence.py` |
| `tooling/tests/close/test_evidence_workflow.py` | `scripts/test_evidence_workflow.py` | as is | 2 | paths only |
| `tooling/tests/close/test_phase_table.py` | none | with changes | 6 | follows `phase-table.py`: sets Day 12 itself, as the driver's project file would; one new test of Day 1 |
| `tooling/tests/close/test_relabel.py` | `scripts/test_relabel.py` | as is | 6 | follows `relabel.py` (decision 2) |
| `tooling/tests/counts/test_driver_runs.py` | none | stays | - | follows `driver-runs.py` |
| `tooling/tests/counts/test_infra_summary.py` | `scripts/test_infra_summary.py` | as is | 2 | paths only |
| `tooling/tests/counts/test_pr_times.py` | none | as is | 7 | follows `pr-times.py` |
| `tooling/tests/counts/test_replay_history.py` | none | with changes | 4 | follows `replay-history.py`: the key test changes a file under `tests/` (:200-206), and the live-only test takes a second variable (:266-277) |
| `tooling/tests/gates/test_brief_check.py` | none | as is | 6 | follows `brief-check.py` |
| `tooling/tests/gates/test_case_count.py` | none | as is | 6 | follows `case-count.py` |
| `tooling/tests/gates/test_code_size.py` | none | with changes | 7 | follows `code-size.py`: the driver-import rule tests (:246-290, :355) |
| `tooling/tests/gates/test_criteria_wording.py` | `scripts/test_criteria_wording.py` | as is | 2 | paths only |
| `tooling/tests/gates/test_diff_limit.py` | `scripts/test_diff_limit.py` | as is | 2 | paths only |
| `tooling/tests/gates/test_invariants.py` | `scripts/test_invariants.py` | as is | 3 | follows `invariants.py` |
| `tooling/tests/gates/test_lost_asserts.py` | none | as is | 3 | follows `lost-asserts.py` |
| `tooling/tests/gates/test_plan_links.py` | none | with changes | 4, 5 | follows `plan-links.py`: the driver's tests run on a scratch project that sets Day 11 and writes the backfill (:42); two more classes hold the kit's Day 1 and the repository's own run; in PR 5 the project file's `counted_from.plan_lines` and the backfill's name |
| `tooling/tests/gates/test_pr_names.py` | `scripts/test_pr_names.py` | as is | 2 | paths only |
| `tooling/tests/gates/test_pre_push.py` | none | with changes | 7 | follows `pre-push.py`: the driver's parts at :48-49, :145-153, :165, :269-320 |
| `tooling/tests/gates/test_service_wiring.py` | `scripts/test_service_wiring.py` | as is | 2 | paths only |
| `tooling/tests/gates/test_test_parallel.py` | none | stays | - | follows `test-parallel.py` |
| `tooling/tests/guards/test_auditor_clone.py` | none | as is | 3 | follows `auditor-guard.py` |
| `tooling/tests/guards/test_auditor_guard.py` | `scripts/test_auditor_guard.py` | as is | 3 | follows `auditor-guard.py` |
| `tooling/tests/guards/test_cap_output.py` | `scripts/test_cap_output.py` | as is | 2 | paths only |
| `tooling/tests/guards/test_file_size.py` | none | as is | 7 | follows `file-size.py` |
| `tooling/tests/guards/test_guards_root.py` | none | as is | 3 | new; each guard finds the root two folders up |
| `tooling/tests/guards/test_read_guard.py` | `scripts/test_read_guard.py` | as is | 2 | paths only |
| `tooling/tests/guards/test_refusal_log.py` | `scripts/test_refusal_log.py` | as is | 3 | follows `refusal_log.py` |
| `tooling/tests/guards/test_session_size.py` | none | as is | 3 | follows `session-size.py` |
| `tooling/tests/guards/test_step_guard.py` | `scripts/test_step_guard.py` | as is | 3 | follows `step-guard.py` |
| `tooling/tests/start/test_behaviour_index.py` | `scripts/test_behaviour_index.py` | as is | 2 | paths only |
| `tooling/tests/start/test_setup_bypass.py` | none | as is | 7 | follows `setup-check.py` |
| `tooling/tests/start/test_setup_required.py` | none | with changes | 7 | follows `setup-check.py`: the `OWN` split (:55-79), with a check of its own named in the test; reads the rule from `README.md` (:94) |
| `tooling/tests/start/test_setup_review.py` | none | as is | 7 | follows `setup-check.py` |
| `tooling/tests/test_gate_track_reviewer.py` | none | as is | 4 | new; the track-reviewer gate in `token-usage.py` |
| `tooling/tests/test_lint_config.py` | `scripts/test_lint_config.py` | as is | 2 | asserts `.flake8` excludes both `scripts` and `tooling` |
| `tooling/tests/test_path_map.py` | none | as is | 3 | follows `path_map.py`; opens the real map |
| `tooling/tests/test_picker_gone.py` | none | stays | - | guards a removal of the driver's Day 14 |
| `tooling/tests/test_replay_set.py` | `scripts/test_replay_set.py` | as is | 2 | paths only |
| `tooling/tests/test_scripts_layout.py` | none | as is | 7 | new; checks `tooling/README.md` against the folders |
| `tooling/tests/test_token_usage_container.py` | none | as is | 4 | follows `token-usage.py --container` |
| `tooling/tests/test_token_usage_prices.py` | none | as is | 4 | follows `token-usage.py` |
| `tooling/token-usage.py` | `scripts/token-usage.py` | as is | 4 | the kit's, grown: sessions.json, counted.json, cost past 150k, the track-reviewer gate; `--container` does nothing unless used |
