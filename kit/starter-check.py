"""The starter check (CHANGES.md item 72): what a person who copies this repository and deletes kit/
starts with, made from HEAD.

1. HEAD's files without kit/ in a fresh folder, `git init -b main`, one commit.
2. No day specs: no specs/day-*.
3. spec-drift.py --build with no GitHub remote writes the page, and stderr holds only its NO_REMOTE line.
4. The page boots in node on the data the build put in it (the dashboard's own harness,
   dashboard/tests/dashboard_page/page_harness.py, boot): no error, nothing logged (a graph that cannot be
   drawn says so there), and the example banner showing, since a copy has no day spec yet.
5. No line names a project the kit was built from, except where EXEMPT says why.

    python kit/starter-check.py    # a line per step; on the first that fails, exit 1 with a last line naming it

It needs what the page tests need: numpy and node. Its folder is a temporary one, removed after.
"""
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# Item 72's list. Left out for false hits: `Day \d+` and `#\d+` (the rules' examples, the branch
# grammar), migration, gateway, AWS, Java (TEST_PATH names .java), V1, and Maven (item 60's rules).
# wordtally, the pilot whose tools v2 brought in (item 78).
MARKERS = (r"jobmatch|hackyourfuture|KAN-[0-9]|identity-service|job-service|api-gateway|mvnw|checkstyle|surefire"
           r"|flyway|terraform|localstack|infra-ci|eu-west-1|\bECS\b|wordtally")

# The files that still name one, kept by a maintainer's decision (CHANGES.md, Batch 8), each with why.
EXEMPT = {
    ".claude/agents/architecture-auditor.md": "the source project's system, as marked examples (item 70)",
    ".claude/agents/security-ops-auditor.md": "the source project's system, as marked examples (item 70)",
    ".claude/agents/spec-auditor.md": "evidence from the source project, marked as its (item 61)",
    "specs/README.md": "evidence from the source project and the pilot, marked as theirs (items 63, 78)",
    "CLAUDE.md": "evidence from the source project and the pilot, marked as theirs (items 65, 78)",
    "tooling/breaks/break.py": "the Maven rules, inert for any other command (item 60)",
    "tooling/tests/breaks/test_break.py": "the Maven rules' tests (item 60)",
    "tooling/counts/infra-summary.py": "the infra panel's summary, off without an infra workflow (items 55, 56)",
    "tooling/tests/counts/test_infra_summary.py": "the infra summary's tests (items 55, 56)",
}
# The harness the page's tests share: it loads spec-drift.py and boots the page's script in node.
HARNESS = os.path.join("dashboard", "tests", "dashboard_page", "page_harness.py")


def git(cwd, *args):
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, check=True).stdout


def hits(copy):
    """Each line the marker search finds, outside the exemptions, as (path, line number)."""
    found = subprocess.run(["git", "-C", copy, "grep", "-n", "-I", "-i", "-E", "-e", MARKERS],
                           capture_output=True, encoding="utf-8", errors="replace").stdout
    out = []
    for line in found.splitlines():
        path, n, _ = line.split(":", 2)
        if path not in EXEMPT:
            out.append((path, int(n)))
    return out


def page_data(page):
    """The data the build wrote into the page: its one window.SPEC_DRIFT line."""
    with open(page, encoding="utf-8") as f:
        (line,) = re.findall(r"^window\.SPEC_DRIFT = (.*);$", f.read(), re.M)
    return json.loads(line)


def main():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        copy = os.path.join(tmp, "starter")
        with tarfile.open(fileobj=io.BytesIO(git(ROOT, "archive", "--format=tar", "HEAD"))) as tar:
            members = [m for m in tar.getmembers() if m.name.split("/")[0] != "kit"]
            tar.extractall(copy, members, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
        git(copy, "init", "-q", "-b", "main")
        git(copy, "add", "-A")
        git(copy, "-c", "user.name=starter", "-c", "user.email=starter@example.com", "commit", "-q", "-m", "Start")
        files = len(git(copy, "ls-files").splitlines())
        print(f"1. HEAD without kit/: {files} files, one commit on main")

        days = [f for f in os.listdir(os.path.join(copy, "specs")) if f.startswith("day-")]
        if days:
            raise SystemExit(f"2. failed: {len(days)} day specs in specs/")
        print("2. no day specs")

        spec = importlib.util.spec_from_file_location("starter_harness", os.path.join(copy, HARNESS))
        tests = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tests)
        page = os.path.join(tmp, "index.html")
        env = {k: v for k, v in os.environ.items() if k not in ("GH_REPO", "GH_HOST")}
        built = subprocess.run([sys.executable, os.path.join("dashboard", "build", "spec-drift.py"), "--build", page,
                                "--cache", os.path.join(tmp, "cache.json")],
                               cwd=copy, env=env, capture_output=True, encoding="utf-8", errors="replace")
        # One print, gh's reason in brackets: gh says it in one line with no remote, in several with no token.
        alone = re.fullmatch(re.escape(tests.sd.NO_REMOTE) + r" \(gh repo view: .*\)\n", built.stderr, re.S)
        if built.returncode or not os.path.exists(page) or not alone or "Traceback" in built.stderr:
            raise SystemExit(f"3. failed: exit {built.returncode}, page written: {os.path.exists(page)}, "
                             f"stderr: {built.stderr.strip()[-300:]!r}")
        print("3. spec-drift.py --build wrote the page; stderr: the NO_REMOTE line alone")

        data = page_data(page)
        booted = tests.boot(data)
        banner = booted["banner"] or {}
        if booted["error"] or booted["logged"] or not data.get("demo") or banner.get("hidden") is not False:
            raise SystemExit(f"4. failed: error {booted['error']!r}, logged: {booted['logged'][:3]}, "
                             f"example data: {data.get('demo')!r}, banner: {booted['banner']!r}")
        print(f"4. the page boots on its {len(data)} keys of example data: no error, nothing logged, the banner shows")

        found = hits(copy)
        if found:
            named = sorted({path for path, _ in found})
            raise SystemExit(f"5. failed: {len(found)} lines in {len(named)} files name the source project: "
                             f"{', '.join(named)}")
        print(f"5. no line names the source project outside the {len(EXEMPT)} exemptions")
    print("starter check: 5 of 5 steps pass")


if __name__ == "__main__":
    main()
