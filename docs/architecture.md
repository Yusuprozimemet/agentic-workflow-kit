# How the kit is built

[`workflow.md`](workflow.md) draws who does what and what triggers what. This page draws the
parts underneath: the files, the agents, the scripts and the CI that hold a day to the rules in
[`CLAUDE.md`](../CLAUDE.md) and [`specs/README.md`](../specs/README.md). Where the two pages
disagree with the rules, the rules win.

## The parts

Three layers have to agree: `plan.md`, the day specs and the code. Agents read them, scripts
check them, CI runs the scripts on every pull request, and the dashboard measures them after each
merge.

```mermaid
flowchart TB
    subgraph Truth["Three layers that must agree"]
        P["plan.md<br/>the goal, in phases"]
        S["specs/day-NN-*.md<br/>the steps, criteria new / hold"]
        C["code on main"]
        P --> S --> C
    end

    subgraph People["People"]
        M["Maintainer<br/>decides, merges"]
        MS["Main session<br/>specs, briefs, review,<br/>breaks, commits, PRs"]
    end

    subgraph Agents[".claude/agents/"]
        PA[plan-auditor]
        SA[spec-auditor]
        TR[track-reviewer]
        IM[implementer]
        DR[defect-rater]
        EOP["three end-of-phase auditors"]
        OPT["by hand only: instrument-auditor,<br/>brief-improver"]
    end

    subgraph Tools["tooling/ and dashboard/build/"]
        BRK[break.py]
        SR["seen-red.py, track-red.py"]
        EV["evidence.py, close-evidence.py"]
        RL[relabel.py]
        GD[auditor-guard.py]
        SD["spec-drift.py, token-usage.py"]
        CHK["pr-names, invariants,<br/>criteria-wording, behaviour-index,<br/>plan-links, case-count, code-size,<br/>check-links, service-wiring"]
    end

    subgraph GH["GitHub"]
        PRC["pr-checks.yml, tests.yml,<br/>track-breaks.yml"]
        EVY[evidence.yml]
        DBY[dashboard.yml]
        RCK[recheck.yml]
        DATA[(dashboard-data branch)]
        PAGES[(GitHub Pages)]
    end

    M -- "start Day N / merged" --> MS
    MS --> PA & SA & TR & IM & DR & EOP
    MS --> BRK & SR & RL
    GD -. guards .- PA & SA & TR & EOP & OPT
    MS -- PR --> PRC --> CHK
    PRC -- "green or red" --> M
    M -- merge --> EVY --> EV
    M -- merge --> DBY --> SD --> PAGES
    M -- merge --> RCK --> DATA --> SD
    MS -- "session hooks: publish-counts.py" --> DATA
    PAGES -- "where we are" --> M
```

What decides and what only records:

```mermaid
flowchart LR
    subgraph Decides
        CODE["code on main<br/>what the system does"]
        SPEC["merged spec<br/>what a day promised"]
        PLAN["plan.md<br/>the goal"]
    end
    subgraph Records["Records: correct these, never the reverse"]
        DASH[dashboard]
        TRK[tracker, if any]
        MEM[memory]
        LAB[docs/lab-notebook.md]
    end
    CODE --> DASH
    SPEC --> DASH & TRK & LAB
    CODE --> MEM
```

Where each part lives:

```mermaid
flowchart LR
    ROOT((repository))
    ROOT --> CL["CLAUDE.md<br/>principles, working order,<br/>pitfalls"]
    ROOT --> PL["plan.md<br/>phases, stopping points"]
    ROOT --> SP["specs/<br/>README.md, _template.md,<br/>_short-template.md,<br/>day-NN-*.md, changes/, breaks/"]
    ROOT --> AG[".claude/<br/>agents/ (ten briefs),<br/>settings.json (hooks)"]
    ROOT --> SC["tooling/<br/>the tools and their tests,<br/>a folder for each kind"]
    ROOT --> DB["dashboard/<br/>build/, page/, tests/"]
    ROOT --> GHD[".github/<br/>workflows/, PR template"]
    ROOT --> DOC["docs/<br/>procedure.md, workflow.md,<br/>architecture.md, end-to-end.md,<br/>outside-review.md, lab-notebook.md"]
    ROOT --> CFG["dashboard/config.json<br/>services, frozen, areas, test_count,<br/>counted_from, abilities, test_groups"]
```

## Roles and their limits

Only the main session and the implementer write, and only the main session commits. The others
read from a fresh context and report; the maintainer decides what their findings become.

```mermaid
flowchart TB
    subgraph Writes["May write"]
        MS["Main session<br/>specs, follow-up PRs, review,<br/>breaks, commits, PRs"]
        IM["implementer<br/>code and tests only,<br/>never commits or pushes"]
    end
    subgraph ReadOnly["Read-only, fresh context, own brief"]
        PA["plan-auditor<br/>plan, specs and code"]
        SA["spec-auditor<br/>one day's claims and checks"]
        TR["track-reviewer<br/>one track: the brief, then the diff"]
        DR["defect-rater<br/>Read tool only, blind text"]
        E3["security-ops, agentic-engineering,<br/>architecture: after the last phase"]
        BH["instrument-auditor, brief-improver:<br/>only when the maintainer asks"]
    end
    MX["Maintainer<br/>the only one who merges"]
    ReadOnly -- advice --> MS
    MS -- PRs --> MX
```

The auditors are held to reading by the hooks in [`.claude/settings.json`](../.claude/settings.json),
which run [`tooling/guards/auditor-guard.py`](../tooling/guards/auditor-guard.py). The guard reads the command,
not what a program does: a `python -c` that writes a file gets through.

```mermaid
sequenceDiagram
    participant A as Auditor
    participant H as Hooks
    participant G as auditor-guard.py
    participant Git as repository

    Note over G: acts only for the six auditors with Bash<br/>and the track-reviewer
    A->>H: Bash "git commit ..." or "gh pr create"
    H->>G: pre (PreToolUse)
    G-->>A: exit 2, blocked
    A->>H: Bash "git log", "gh pr view"
    H->>G: pre
    G-->>A: exit 0, runs
    A->>H: finishes (SubagentStop)
    H->>G: stop
    G->>Git: compare HEAD, refs, stash, status, contents
    alt changed
        G-->>A: exit 2, sent back once
    else unchanged
        G-->>H: passes
    end
```

## Phases

```mermaid
flowchart TD
    A([Phase starts]) --> B["plan-auditor on the phase"]
    B --> D1["Day 1 ... Day N"]
    D1 --> E{"Last closing PR<br/>of the phase merged?"}
    E -- no --> D1
    E -- yes --> F["evidence gate, dashboard refresh"]
    F --> G["plan-auditor on the phase that ended<br/>and on the next"]
    G --> H{"Stopping point<br/>in plan.md?"}
    H -- yes --> I["plan-auditor on the whole plan;<br/>'## Course correction after Phase N'<br/>before going on"]
    H -- no --> J
    I --> J{"Last phase?"}
    J -- yes --> K["three end-of-phase auditors,<br/>each from a fresh context"]
    J -- no --> L([Stop until the maintainer says go on])
    K --> L
```

## A day

```mermaid
flowchart TD
    S(["'start Day N'"]) --> Q{"First day<br/>of a phase?"}
    Q -- yes --> PA[plan-auditor]
    Q -- no --> SA
    PA --> SA["spec-auditor"]
    SA --> SC["spec-change PR<br/>day-NN/spec-&lt;slug&gt;"]
    SC --> W1{{"wait: merged"}}
    W1 --> T0["Track 0, if any:<br/>tests that hold before and after"]
    T0 --> TR["track PR from fresh main<br/>day-NN/track-X-&lt;slug&gt;"]
    TR --> W3{{"wait: merged"}}
    W3 --> DS[refresh dashboard]
    DS --> MORE{more tracks?}
    MORE -- yes --> TR
    MORE -- no --> CL["closing PR<br/>day-NN/close-the-day"]
    CL --> W4{{"wait: merged"}}
    W4 --> GATE["evidence.yml run for the merge commit"]
    GATE -- "failed, missing, pending" --> BLOCK([blocked until resolved])
    GATE -- passed --> DS2["spec-drift.py prints the next step"]
    DS2 --> NEW(["next step in a new session"])
```

Branches never stack: each starts from `main` after the previous one merged.

```mermaid
gitGraph
    commit id: "Day 11 closed"
    branch day-12/spec-fix
    commit id: "spec change"
    checkout main
    merge day-12/spec-fix
    branch day-12/track-a-parser
    commit id: "track A"
    checkout main
    merge day-12/track-a-parser
    branch day-12/track-b-output
    commit id: "track B"
    checkout main
    merge day-12/track-b-output
    branch day-12/close-the-day
    commit id: "ticks, Notes, breaks"
    checkout main
    merge day-12/close-the-day
```

A track, between two "merged":

```mermaid
sequenceDiagram
    actor M as Maintainer
    participant S as Main session
    participant R as track-reviewer
    participant I as implementer
    participant T as scripts
    participant CI as CI

    M->>S: merged
    S->>S: pull main, branch the track
    S->>T: brief-check.py
    S->>R: "brief": callers, fakes, expected counts
    R-->>S: findings, the brief fixed first
    S->>I: brief: files, changes, tests, expected outputs
    I->>T: the tests first: seen-red.py -- test command
    T-->>I: "seen red: ... on main → ..."
    I-->>S: the code, a report and the diff, no commit
    S->>R: "diff", with the PR body's draft
    R-->>S: findings
    S->>S: review the diff, re-count its numbers
    S->>T: break.py --find ... --replace ... -- check
    T->>T: check passes before the break, then run it with the break
    T-->>S: "broken: what → what it reported"
    S->>T: commit, then pre-push.py --skip-tests
    S->>CI: push, open the PR
    CI-->>M: green or red
    S-->>M: the PR, then stop
```

## A criterion

```mermaid
stateDiagram-v2
    [*] --> Drafted: from _template.md
    Drafted --> Audited: spec-auditor runs the check
    Audited --> Drafted: wrong, or cannot fail: spec-change PR
    Audited --> New: fails on today's code
    Audited --> Hold: true today, must stay true
    New --> SeenRed: fails on the base (seen-red.py)
    SeenRed --> Green: the track lands
    Hold --> Broken: broken on purpose once (break.py)
    Broken --> Green: code put back, the break never merges
    Green --> Ticked: closing PR, with evidence
    Ticked --> Replayed: evidence.py at the closing commit
    Replayed --> InForce: behaviour-index.py lists it
    InForce --> Replaced: a later "Replaces:" line
    Replaced --> [*]
```

Outside the days, a change takes the lowest rung that qualifies
([size of change](../specs/README.md#size-of-change)): an area branch when no product behaviour
changes, a short spec for one small behaviour change:

```mermaid
flowchart TD
    Q{"What kind of change?"}
    Q -- "no product behaviour:<br/>tooling, docs, dashboard, CI, plan" --> AREA["area branch<br/>area/slug, no spec"]
    Q -- "part of the plan" --> DAY["day spec<br/>specs/day-NN-slug.md"]
    Q -- "small, one PR, no contract test,<br/>no frozen file, no Replaces:" --> SHORT["short spec<br/>specs/changes/slug.md<br/>on change/slug"]
    AREA --> ARF["one PR: diff limit,<br/>seen red and broken: when it has a check"]
    DAY --> DAYF["spec-change PR, tracks, closing PR<br/>criteria CNN.M"]
    SHORT --> SHF["spec and code in one PR<br/>criteria S-slug.N"]
    DAYF & SHF --> BI[behaviour-index.py]
```

## Before a push

```mermaid
flowchart TD
    A["implementer's diff"] --> B["track-reviewer, then the<br/>main session, read it"]
    B --> C{"a new test?"}
    C -- yes --> D["seen-red.py: the branch's tests<br/>on main's code, in a scratch worktree"]
    D --> D1{"failed there?"}
    D1 -- no --> X["the test does not see the change"]
    D1 -- yes --> E
    C -- "no, a hold" --> E["break.py: one exact replacement,<br/>no shell, bytes put back"]
    E --> F["check passes before the break;<br/>copy its broken: line"]
    F --> G["delete old reports, run the related tests,<br/>read the reports, not exit codes"]
    G --> H["commit; pre-push.py --skip-tests:<br/>names, 400 lines, links, code size, style;<br/>re-read the counts"]
    H --> I{"a frozen file needs an edit,<br/>or a criterion cannot be met?"}
    I -- yes --> STOP(["stop and ask, record it"])
    I -- no --> J["PR, wait for 'merged'"]
```

## CI

On every pull request, `pr-checks.yml` runs the scripts, `tests.yml` the project's tests and the
dashboard's, and `track-breaks.yml` a track's breaks; `spec-drift-tests.yml` runs the tools' own
tests when they change, and `evidence.yml` rehearses a close's replay.

```mermaid
flowchart LR
    PR((pull request)) --> J1["Description uses the template"]
    PR --> J2["Diff stays reviewable<br/>pr-checks.yml"]
    PR --> J3["Frozen files stay unedited<br/>invariants.py"]
    PR --> J4["Every service is wired<br/>service-wiring.py"]
    PR --> J5["Replaces: lines name real criteria<br/>behaviour-index.py"]
    PR --> J6["Branch, title, commits and keys agree<br/>pr-names.py"]
    PR --> J7["Track tests seen red<br/>track-red.py"]
    PR --> J8["Criteria keep their wording<br/>criteria-wording.py"]
    PR --> J9["Plan links quote the plan's words<br/>plan-links.py"]
    PR --> J10["A changed brief shows its case count<br/>case-count.py"]
    PR --> J11["Links in the Markdown touched<br/>check-links.py"]
    PR --> J12["Code size stays within limits<br/>code-size.py"]
    PR --> J13["Style check<br/>STYLE_CHECK_COMMAND"]
    PR --> J14["Tests<br/>tests.yml"]
    PR --> J15["A track's breaks replay<br/>track-breaks.py"]
    PR --> J16["A closed day's evidence replays<br/>close-evidence.py --rehearse"]
    PR --> J17["Dashboard metric tests gate<br/>spec-drift-tests.yml"]
    J1 & J2 & J3 & J4 & J5 & J6 & J7 & J8 & J9 & J10 & J11 & J12 & J13 & J14 & J15 & J16 & J17 --> RESULTS["CI results"]
    RESULTS --> BP{"checks required by<br/>branch protection"}
    BP -- green --> MERGE["the maintainer may merge"]
```

Branch protection must be configured separately; not every CI job shown is required by the
starter configuration. `Track tests seen red` also needs `TRACK_RED_RUNNER` set to the project's runner: unset,
it fails every track that owns a `new` criterion. The project puts its test command in `tests.yml` and
requires "Tests"; see the
[setup instructions](../README.md#starting-a-project-from-it).

## The close

```mermaid
sequenceDiagram
    participant S as Main session
    participant R as relabel.py
    participant DR as defect-rater
    participant PR as Closing PR

    S->>S: tick criteria, write Notes, lab notebook
    S->>S: close-views.py: the Defects section, from the Notes
    Note over S,DR: at a phase's last close only
    S->>R: blind, the phase's day specs, --out dir
    R-->>S: blind.md, tags stripped
    S->>DR: blind.md
    DR-->>S: labels.json
    S->>R: compare dir
    R-->>S: each disagreement
    S->>PR: a decision on each disagreement
    Note over S,PR: every close
    S->>PR: specs/breaks/day-NN.json
```

After a closing PR merges, including by squash merge, CI replays its evidence. The next session
checks the run for that closing commit before advancing; this gate is procedural, not an automatic
block on starting work:

```mermaid
flowchart TD
    MG([closing PR merged]) --> EVY["evidence.yml<br/>close-evidence.py"]
    MG --> DBY["dashboard.yml"]
    EVY --> E1["the named tests exist"]
    EVY --> E2["the Verify lines run and print<br/>what their comments say"]
    EVY --> E3["each recorded break, replayed,<br/>makes its check fail"]
    E1 & E2 & E3 --> RES{result}
    RES -- "missing, stale, failed<br/>or an execution error" --> B[blocked]
    RES -- passed --> OK["next step may start"]
    DBY --> SD["spec-drift.py --build"] --> PG[(GitHub Pages)]
```

## The dashboard

[`dashboard/build/spec-drift.py`](../dashboard/build/spec-drift.py) reads git, GitHub and the specs, and builds
the page; the page runs nothing.

```mermaid
flowchart LR
    subgraph Inputs
        GL["main's merge and squash commits<br/>and PR metadata"]
        GHAPI["PRs and their<br/>broken: and seen red: lines"]
        SPECS["specs: criteria,<br/>Defect and Hand-off lines"]
        CFG[dashboard/config.json]
        TOK["dashboard-data branch:<br/>the counts, the re-check rows"]
        EVJ[evidence-checks.json]
    end
    SDP[spec-drift.py]
    GL & GHAPI & SPECS & CFG & TOK & EVJ --> SDP
    SDP --> PAGE["dashboard/page/"]
    subgraph Page["What the page asks"]
        P1["Where is it going?"]
        P2["What happens inside a Day?"]
        P3["What can it do,<br/>and can it be trusted?"]
        P4["Can it be left alone?<br/>(where a driver runs it)"]
        P5["What does it take?"]
        P6["Is it on the plan's yardsticks?"]
        P7["Do the specs follow the plan?"]
        P8["Where did the work<br/>and the time go?"]
        P9["Where does each file belong?"]
    end
    PAGE --> P1 & P2 & P3 & P4 & P5 & P6 & P7 & P8 & P9
```

## One session per step

Every reply re-reads the whole conversation, so a step starts in a new session; the files carry
what it needs.

```mermaid
flowchart LR
    A["step merged,<br/>gate passed"] --> B["spec-drift.py<br/>prints the next step"]
    B --> N["new session reads CLAUDE.md,<br/>the spec, spec-drift.json, memory"]
    B -. "or keep it" .-> K["/compact"]
    N & K --> D[next step]
```
