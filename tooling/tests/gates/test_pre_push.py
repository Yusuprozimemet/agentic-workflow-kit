"""The PR checks against their local runner (tooling/gates/pre-push.py), and each CI job's time limit."""

import argparse
import contextlib
import glob
import importlib.util
import io
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

import yaml

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORKFLOWS = sorted(glob.glob(os.path.join(HERE, "..", ".github", "workflows", "*.yml")))
SPEC = importlib.util.spec_from_file_location("pre_push", os.path.join(HERE, "gates", "pre-push.py"))
pp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pp)
# A job that runs nothing of its own: it sums up the jobs it needs, or decides whether they run.
NOT_A_CHECK = {"Dashboard metric tests gate"}
# The jobs the required "Tests" check sums up: the "Tests" line of tooling/gates/pre-push.py runs what
# they run.
PARTS_OF_TESTS = {"Project tests, shard ${{ matrix.shard }}", "Dashboard tests"}


def workflows():
    for path in WORKFLOWS:
        with open(path, encoding="utf-8") as f:
            flow = yaml.safe_load(f)
        yield os.path.basename(path), flow.get("on", flow.get(True)) or {}, flow["jobs"]


class PrePushTest(unittest.TestCase):
    def names(self, files=("scripts/x.py", "README.md"), variables=None, **args):
        a = argparse.Namespace(**{"body": None, "title": None, "skip_tests": False, **args})
        variables = {"STYLE_CHECK_COMMAND": "", "TRACK_RED_RUNNER": "pytest"} if variables is None else variables
        return {name: what for name, what in pp.checks(a, "HEAD", "tooling/x", list(files), variables)}

    def test_the_projects_tests_run_before_the_dashboards(self):
        dashboard = ["-m", "unittest", "discover", "-s", "dashboard/tests", "-t", "."]
        self.assertEqual([c[1:] for c in self.names()["Tests"]], [dashboard])
        with mock.patch.object(pp, "PROJECT_TESTS", (["mine", "-q"],)):
            found = self.names()["Tests"]
        self.assertEqual(found[0][-1], "-q", "the project's own command does not run first")
        self.assertEqual([c[1:] for c in found[1:]], [dashboard])
        self.assertEqual(self.names(skip_tests=True)["Tests"], "skip: --skip-tests")

    def test_the_style_check_and_the_seen_red_run_read_the_repositorys_variables(self):
        lines = self.names(variables={"STYLE_CHECK_COMMAND": "lint . && fmt", "TRACK_RED_RUNNER": "npm"})
        self.assertEqual(lines["Style check"], ["lint . && fmt"])
        [red] = lines["Track tests seen red"]
        self.assertEqual(red[red.index("--runner") + 1], "npm")
        # Unset, CI checks no style, and track-red.py decides what a track without a runner is.
        lines = self.names(variables={"STYLE_CHECK_COMMAND": "", "TRACK_RED_RUNNER": ""})
        self.assertEqual(lines["Style check"], "skip: STYLE_CHECK_COMMAND is not set, so CI checks no style either")
        [red] = lines["Track tests seen red"]
        self.assertEqual(red[red.index("--runner") + 1], "")
        # One that cannot be read is no pass, and not taken for unset.
        lines = self.names(variables={"STYLE_CHECK_COMMAND": None, "TRACK_RED_RUNNER": None})
        self.assertEqual(lines["Style check"], "skip: cannot read STYLE_CHECK_COMMAND, CI runs it")
        self.assertEqual(lines["Track tests seen red"], "skip: cannot read TRACK_RED_RUNNER, CI runs it")

    def test_a_variable_is_the_environments_then_githubs_and_unreadable_is_not_unset(self):
        def answer(code, out="", err=""):
            return mock.patch.object(pp.subprocess, "run", lambda *a, **k: argparse.Namespace(returncode=code, stdout=out, stderr=err))
        with mock.patch.dict(os.environ):
            os.environ.pop("STYLE_CHECK_COMMAND", None)
            with answer(0, "lint .\n"):
                self.assertEqual(pp.variable("STYLE_CHECK_COMMAND"), "lint .")
            with answer(1, err="gh: Not Found (HTTP 404)"):
                self.assertEqual(pp.variable("STYLE_CHECK_COMMAND"), "")
            with answer(1, err="gh: Resource not accessible (HTTP 403)"):
                self.assertIsNone(pp.variable("STYLE_CHECK_COMMAND"))
            os.environ["STYLE_CHECK_COMMAND"] = "mine"
            with answer(0, "lint ."):
                self.assertEqual(pp.variable("STYLE_CHECK_COMMAND"), "mine")

    def test_a_command_given_as_text_runs_in_the_shell(self):
        code, output = pp.run(["echo one && echo two"], dict(os.environ))
        self.assertEqual((code, [line.strip() for line in output.splitlines()[1:]]), (0, ["one", "two"]))

    def test_the_starter_check_runs_only_in_the_kit(self):
        # A project has deleted kit/, and CI's job skips the step there.
        name = "The starter names no project"
        for there, commands in ((True, [["kit/starter-check.py"]]), (False, [])):
            with mock.patch.object(pp, "has", lambda path, given=there: given and path == "kit/starter-check.py"):
                self.assertEqual([c[1:] for c in self.names()[name]], commands)

    def test_the_scripts_tests_of_both_places_run_when_one_of_either_changes(self):
        # The scripts' tests sit in tooling/tests/ and two are held beside their scripts: a change to a
        # test in either place starts the run, here and in CI, and the run holds the tests of both.
        both = ("tooling/tests/gates/test_pre_push.py", "tooling/start/test_setup_check.py")
        for changed in both:
            ran = [command[1] for command in self.names(files=(changed,))["Drift and gap move when they should"]]
            for test in both:
                self.assertIn(test, ran, changed)
        # A change to the index alone runs the test that holds it to the folder.
        index = [command[1] for command in self.names(files=("tooling/README.md",))["Drift and gap move when they should"]]
        self.assertIn("tooling/tests/test_scripts_layout.py", index)
        # The page's data builder sits in dashboard/build/pipeline/, a folder deeper: a change to one of its modules alone,
        # or to the package that puts them on the path, starts the run too (skipped, the gate would pass unrun).
        # So does a change to the data contract alone, which its test holds to the code.
        for changed in ("dashboard/build/pipeline/counts/spec_drift_views.py", "dashboard/build/pipeline/__init__.py",
                        "dashboard/build/pipeline/contract.json"):
            ran = [command[1] for command in self.names(files=(changed,))["Drift and gap move when they should"]]
            # the scripts' tests that read the build run; the dashboard's own run in Tests (#335)
            self.assertIn("tooling/tests/start/test_behaviour_index.py", ran, changed)
        self.assertIsNone(pp.DRIFT_PATHS.match("dashboard/build/pipeline/sources/deeper/x.py"))
        # The page's tests sit a folder deeper too, run by dashboard/tests/test_dashboard_page.py: a change to one of
        # them, or to their harness, alone starts the run.
        for changed in ("dashboard/tests/dashboard_page/test_page_cell.py", "dashboard/tests/dashboard_page/page_harness.py"):
            self.assertTrue(pp.DRIFT_PATHS.match(changed), changed)
        # The page's script is parts in dashboard/page/js/, listed by index.html: a change to one part alone starts it.
        self.assertTrue(pp.DRIFT_PATHS.match("dashboard/page/js/cell.js"))
        # And its stylesheet is parts in dashboard/page/css/, listed the same way.
        self.assertTrue(pp.DRIFT_PATHS.match("dashboard/page/css/cell.css"), "a stylesheet part does not start the run")
        [(_, _, jobs)] = [w for w in workflows() if w[0] == "spec-drift-tests.yml"]
        steps = [s for job in jobs.values() for s in job.get("steps", [])]
        [paths] = [s["env"]["PATHS"] for s in steps if "PATHS" in (s.get("env") or {})]
        self.assertEqual(paths == pp.DRIFT_PATHS.pattern, True, "CI's PATHS filter is not pre-push's DRIFT_PATHS")
        loops = [s for s in steps if "for t in tooling/test_*.py tooling/start/test_*.py tooling/tests/test_*.py tooling/tests/*/test_*.py;"
                 in s.get("run", "")]
        self.assertEqual(len(loops), 1, "steps of spec-drift-tests.yml that loop over the tests of every place")

    def test_the_guards_tests_run_when_a_guard_or_its_test_changes(self):
        # The guards sit in tooling/guards/ and their tests in tooling/tests/guards/ since #337: a change to
        # either starts the run, here and in CI, and the run holds them.
        for changed in ("tooling/guards/step-guard.py", "tooling/tests/guards/test_step_guard.py"):
            self.assertTrue(pp.DRIFT_PATHS.match(changed), changed)
            ran = [command[1] for command in self.names(files=(changed,))["Drift and gap move when they should"]]
            self.assertIn("tooling/tests/guards/test_step_guard.py", ran, changed)
            self.assertIn("tooling/tests/gates/test_pre_push.py", ran, changed)

    def test_skip_tests_leaves_the_scripts_own_tests_to_ci(self):
        # They took 7 min 38 s here and 1 min 10 s in CI (2026-12-25), which runs them on the same files.
        # A list is reduced to a word: its commands hold this machine's paths.
        lines = self.names(files=("tooling/gates/pre-push.py",), skip_tests=True)
        for name, said in (("Drift and gap move when they should", "skip: --skip-tests, CI runs the scripts' own tests"),
                           ("Token counts on Windows", "skip: --skip-tests, CI runs it")):
            self.assertIn(name, lines)
            what = lines[name]
            self.assertEqual(what if isinstance(what, str) else "runs", said, name)
        # Without the flag they run; a branch that changes none of the scripts has nothing to skip.
        plain = self.names(files=("tooling/gates/pre-push.py",))["Drift and gap move when they should"]
        self.assertIsInstance(plain, list)
        self.assertEqual(self.names(files=("tooling/gates/pre-push.py",))["Token counts on Windows"], "skip: in the line above")
        self.assertIn("tooling/tests/gates/test_pre_push.py", [command[1] for command in plain])
        lines = self.names(files=("docs/workflow.md",), skip_tests=True)
        self.assertEqual(lines["Drift and gap move when they should"], [])
        self.assertEqual(lines["Token counts on Windows"], [])

    def test_skip_tests_leaves_the_seen_red_run_and_the_replay_to_ci(self):
        # On #448 they took 191 s and 533 s here, and 51 s and 1 min 31 s in CI, which runs both.
        lines = self.names(skip_tests=True)
        for name, said in (("Track tests seen red", "skip: --skip-tests, CI runs it"),
                           ("A closed day's evidence replays", "skip: --skip-tests, CI replays it")):
            self.assertIn(name, lines)
            what = lines[name]
            self.assertEqual(what if isinstance(what, str) else "runs", said, name)
        # Without the flag both run, the replay in full.
        lines = self.names()
        self.assertEqual([c[1] for c in lines["Track tests seen red"]], ["tooling/breaks/track-red.py"])
        replay = lines["A closed day's evidence replays"]
        self.assertEqual([c[1] for c in replay], ["tooling/close/close-evidence.py"])
        self.assertIn("--rehearse", replay[0])
        self.assertNotIn("--text-only", replay[0])

    def test_the_break_lines_are_read_as_text_before_anything_else(self):
        # #448: seven lines that were a fault of the text alone were reported 497.6 s into the run.
        for skip in (False, True):
            a = argparse.Namespace(body=None, title=None, skip_tests=skip)
            found = pp.checks(a, "HEAD", "day-01/close-the-day", ["README.md"])
            self.assertTrue(found, "pre-push.py lists no check")
            name, what = found[0]
            self.assertEqual(name, "Break lines read as text", skip)
            self.assertEqual([c[1:] for c in what], [["tooling/close/close-evidence.py", "--rehearse", "day-01/close-the-day",
                                                      "--base", "HEAD", "--head", "HEAD", "--text-only"]], skip)

    def test_a_line_of_this_script_alone_names_the_ci_check_it_is_part_of(self):
        local = {name.strip('"') for name in self.names()}
        ci = {job["name"] for flow, on, jobs in workflows() if "pull_request" in on
              for job in jobs.values() if job.get("name")}
        part_of = getattr(pp, "PART_OF", {})
        self.assertEqual(sorted(part_of), ["Break lines read as text"])
        for line, check in part_of.items():
            self.assertIn(line, local)
            self.assertNotIn(line, ci)
            self.assertIn(check, ci)
            self.assertIn(check, local)

    # The tooling tests read these real files, so a change to one alone must start the run (#374 G6).
    def test_every_real_file_the_tests_read_starts_the_run(self):
        self.assertNotEqual(WORKFLOWS, [], "no workflow file found")
        root = os.path.join(HERE, "..")
        for path in [os.path.relpath(w, root).replace(os.sep, "/") for w in WORKFLOWS] + [
                "README.md", "specs/_template.md", ".flake8", "tooling/path-map.json"]:
            with self.subTest(path):
                self.assertTrue(pp.DRIFT_PATHS.match(path), path)
        # The root file only: another folder's starts nothing.
        self.assertFalse(pp.DRIFT_PATHS.match("services/x/README.md"))

    def test_the_tests_line_carries_the_runs_count(self):
        # Without --skip-tests the line says how many tests ran.
        output = "$ py -m pytest\nRan 738 tests in 401.2s (8 workers; slowest test_on.py 190.0s)\nOK\n"
        self.assertEqual(pp.ran_line(output), "Ran 738 tests in 401.2s (8 workers; slowest test_on.py 190.0s)")
        self.assertEqual(pp.ran_line("$ ruff check .\nAll checks passed!\n"), "")

    def test_every_check_ci_runs_on_a_pull_request_has_a_line(self):
        # A check added to CI and not to pre-push.py is the one a first push meets (#212 S23, #213 B12).
        local = {name.strip('"') for name in self.names()}
        missing = [f"{flow}: {job['name']}" for flow, on, jobs in workflows() if "pull_request" in on
                   for job in jobs.values() if job.get("name") and job["name"] not in NOT_A_CHECK | PARTS_OF_TESTS | local]
        self.assertFalse(missing, "CI checks with no line in pre-push.py")

    # A check only pre-push.py runs binds only those who run it (#374 G12).
    # A line of this script alone is allowed only when PART_OF names the CI check that runs it.
    def test_every_line_has_a_ci_check_on_a_pull_request(self):
        local = {name.strip('"') for name in self.names()}
        ci = {job["name"] for flow, on, jobs in workflows() if "pull_request" in on
              for job in jobs.values() if job.get("name")}
        self.assertFalse(sorted(local - ci - set(getattr(pp, "PART_OF", {}))),
                         "pre-push.py lines with no CI job on a pull request")
        # The name alone could be a job that runs nothing.
        links = [job for flow, _, jobs in workflows() if flow == "pr-checks.yml"
                 for job in jobs.values() if job.get("name") == "Links in the Markdown touched"]
        self.assertEqual(len(links), 1, "jobs of pr-checks.yml named Links in the Markdown touched")
        run = "\n".join(s.get("run", "") for s in links[0].get("steps", []))
        self.assertIn("tooling/gates/check-links.py", run)
        self.assertIn("'*.md'", run)

    # #374 Z2: the size check compares the list with the base's, so both places pass it --base.
    def test_the_code_size_check_runs_against_the_base_in_both_places(self):
        jobs = [job for flow, _, jobs in workflows() if flow == "pr-checks.yml"
                for job in jobs.values() if job.get("name") == "Code size stays within limits"]
        self.assertEqual(len(jobs), 1, "jobs of pr-checks.yml named Code size stays within limits")
        run = "\n".join(s.get("run", "") for s in jobs[0].get("steps", []))
        self.assertIn("tooling/tests/gates/test_code_size.py", run)
        self.assertIn('tooling/gates/code-size.py --base "$BASE_SHA"', run)
        checks = self.names()
        self.assertIn("Code size stays within limits", checks)
        # Without the interpreter's path, which differs between machines.
        commands = [c[1:] for c in checks["Code size stays within limits"] if c[:1] == [pp.PY]]
        self.assertEqual(len(commands), 2, "Python commands of the code size check")
        self.assertIn(["tooling/tests/gates/test_code_size.py"], commands)
        self.assertIn(["tooling/gates/code-size.py", "--base", "HEAD"], commands)

    # A step behind hashFiles() for a file that is gone passes on every pull request and checks
    # nothing (#374 T8). Only a project started from the kit, which has deleted kit/, may lack a kit/
    # script, and only behind that condition: without it the step fails there.
    def test_every_script_a_workflow_runs_is_there(self):
        root = os.path.join(HERE, "..")
        in_kit = os.path.isfile(os.path.join(root, "kit", "SOURCE.md"))
        missing = sorted(
            f"{flow}: {path}"
            for flow, _, jobs in workflows()
            for job in jobs.values()
            for step in job.get("steps", [])
            for path in re.findall(r"python3? +([\w./-]+\.py)\b", step.get("run", ""))
            if not os.path.isfile(os.path.join(root, path))
            and (in_kit or not path.startswith("kit/") or f"hashFiles('{path}') != ''" not in str(step.get("if", "")))
        )
        self.assertFalse(missing, "scripts a workflow runs that are not in the repository")

    def test_what_only_a_pull_request_has_is_a_skip_that_names_it(self):
        checks = self.names()
        self.assertEqual(checks["Branch, title, commits and Jira keys agree"], "skip: pass --title")
        self.assertEqual(checks["Description uses the template"], "skip: pass --body <file>")
        self.assertTrue(checks["A track's breaks replay"].startswith("skip: needs Linux"))
        # Without the interpreter's path, which differs between machines.
        frozen = [c[1:] for c in checks["Frozen files stay unedited"] if c[:1] == [pp.PY]]
        self.assertEqual(len(frozen), 2, "Python commands of the frozen files check")
        self.assertEqual(frozen[0], ["tooling/gates/invariants.py", "HEAD", "HEAD"])
        # A test or an assert removed is a warning there, after the refusals (#374 Q3).
        self.assertEqual(frozen[1], ["tooling/gates/lost-asserts.py", "HEAD", "HEAD"])
        self.assertEqual(checks["Links in the Markdown touched"], [[pp.PY, "tooling/gates/check-links.py", "README.md"]])

    def test_every_ci_job_has_a_time_limit(self):
        # One run on 11 Nov took about 40 minutes (#212, S16).
        for flow, _, jobs in workflows():
            for key, job in jobs.items():
                self.assertIsInstance(job.get("timeout-minutes"), int, f"{flow}: job {key} has no timeout-minutes")

    def job_of(self, key):
        [jobs] = [jobs for flow, _, jobs in workflows() if flow == "tests.yml"]
        self.assertIn(key, jobs)
        return jobs[key]

    def test_each_shard_of_the_projects_tests_has_a_time_budget_and_a_job(self):
        # The dashboard flags a shard near the 5 minutes it is stopped at.
        job = self.job_of("project")
        self.assertEqual(job.get("timeout-minutes"), 5, "a shard of the project's tests has no 5-minute budget")
        shards = ((job.get("strategy") or {}).get("matrix") or {}).get("shard") or []
        self.assertTrue(shards, "the project's job has no shard")
        self.assertEqual(shards, list(range(1, len(shards) + 1)))
        self.assertIs((job.get("strategy") or {}).get("fail-fast"), False,
                      "a failed shard cancels the others, and their failures are not shown")

    def test_the_skeleton_refuses_a_project_that_has_a_day_and_no_tests(self):
        job = self.job_of("project")
        run = "\n".join(step.get("run", "") for step in job["steps"])
        if "not configured" not in run:
            self.skipTest("the project has put its own tests in the job")
        bash = shutil.which("bash") if os.name != "nt" else os.path.join(os.environ.get("ProgramFiles", ""), "Git", "bin", "bash.exe")
        if not (bash and os.path.isfile(bash)):
            self.skipTest("no bash here to run the step in")
        with tempfile.TemporaryDirectory() as tmp:
            os.mkdir(os.path.join(tmp, "specs"))
            codes = [subprocess.run([bash, "-e", "-c", run], cwd=tmp, capture_output=True).returncode]
            with open(os.path.join(tmp, "specs", "day-01-x.md"), "wb"):
                pass
            codes.append(subprocess.run([bash, "-e", "-c", run], cwd=tmp, capture_output=True).returncode)
        self.assertEqual(codes, [0, 1], "exit codes with no Day and with one")

    def test_the_dashboards_tests_still_run(self):
        # A hold: the Tests job waits for whatever jobs there are, so a job that lost its step is not missed by it.
        runs = [step.get("run", "") for step in self.job_of("dashboard").get("steps", [])]
        self.assertTrue([r for r in runs if "-s dashboard/tests" in r], "tests.yml no longer runs the dashboard's tests")

    def test_the_tests_check_sums_up_every_job_and_runs_when_one_failed(self):
        [jobs] = [jobs for flow, _, jobs in workflows() if flow == "tests.yml"]
        named = [key for key, job in jobs.items() if job.get("name") == "Tests"]
        self.assertEqual(len(named), 1, "jobs of tests.yml named Tests")
        job = jobs[named[0]]
        self.assertEqual(job.get("if"), "always()",
                         "the Tests job is skipped, which counts as passed, when a job before it fails")
        self.assertEqual(sorted(job.get("needs") or []), sorted(k for k in jobs if k != named[0]),
                         "the Tests job does not wait for every other job of tests.yml")
        [step] = job.get("steps") or [{}]
        self.assertEqual((step.get("env") or {}).get("RESULTS"), "${{ join(needs.*.result, ' ') }}",
                         "the Tests job does not read the result of every job it waits for")
        run = step.get("run", "")
        self.assertIn('[ -n "$RESULTS" ] || exit 1', run, "the Tests job passes when it read no result at all")
        # The script's one passing case is `success`: a failed, cancelled or skipped job fails the check.
        self.assertEqual(re.findall(r"(\S+)\) ;;", run), ["success"], "the Tests job lets a job that did not succeed pass")
        self.assertIn("*) exit 1 ;;", run, "the Tests job does not fail on a job that did not succeed")

    def test_a_check_that_ran_prints_its_seconds_and_the_run_its_total(self):
        # The pull request times count reads each check's seconds from these lines; a check that
        # ran nothing reads no clock and keeps its line as it was.
        found = [
            ("A check", [[pp.PY, "-c", "pass"]]),
            ("N check", []),
            ("B check", "skip: why"),
            ("C check", [[pp.PY, "-c", "import sys; print('boom'); sys.exit(1)"]]),
        ]
        ticks = iter([0.0, 1.0, 3.5, 4.0, 5.5, 10.0])
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with tempfile.TemporaryDirectory() as kept, \
                mock.patch.object(pp, "checks", lambda *args: found), \
                mock.patch.object(pp, "variable", lambda name: ""), \
                mock.patch.object(pp, "clock", lambda: next(ticks), create=True), \
                mock.patch.object(pp, "KEPT", kept), contextlib.redirect_stdout(out):
            code = pp.main(["--base", "HEAD"])
            out.flush()
        lines = out.buffer.getvalue().decode("utf-8").splitlines()
        self.assertEqual(code, 1)
        self.assertEqual(len(lines), 5, "lines pre-push.py printed")
        self.assertEqual(lines[0], "ok   A check [2.5s]")
        self.assertEqual(lines[1], "ok   N check: nothing to run")
        self.assertEqual(lines[2], "skip B check: why")
        self.assertTrue(lines[3].startswith("FAIL C check [1.5s]: boom (kept: "), "the FAIL line has no seconds")
        self.assertEqual(lines[4], "pre-push: 1 check(s) failed [10.0s]")

    def test_a_warning_of_a_check_that_passed_is_printed_after_its_line(self):
        # lost-asserts.py warns and exits 0: its WARN lines are all pre-push.py shows of it (#374 Q3).
        found = [("A check", [[pp.PY, "-c", "print('$ x'); print('WARN tests/test_a.py: x'); print('OK: y')"]])]
        ticks = iter([0.0, 1.0, 3.5, 5.0])
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with mock.patch.object(pp, "checks", lambda *args: found), \
                mock.patch.object(pp, "variable", lambda name: ""), \
                mock.patch.object(pp, "clock", lambda: next(ticks), create=True), contextlib.redirect_stdout(out):
            code = pp.main(["--base", "HEAD"])
            out.flush()
        lines = out.buffer.getvalue().decode("utf-8").splitlines()
        self.assertEqual(len(lines), 3, "lines pre-push.py printed")
        self.assertEqual(lines[0], "ok   A check [2.5s]")
        self.assertEqual(lines[1], "WARN tests/test_a.py: x")
        self.assertEqual(lines[2], "pre-push: every local check passed [5.0s]")
        self.assertEqual(code, 0)

    def test_the_frozen_files_job_warns_of_a_test_or_an_assert_removed(self):
        jobs = {flow: jobs for flow, _, jobs in workflows()}["pr-checks.yml"]
        self.assertIn("invariants", jobs)
        runs = [step.get("run", "") for step in jobs["invariants"].get("steps", [])]
        self.assertTrue(any("tooling/gates/lost-asserts.py" in run for run in runs),
                        "no step of the invariants job runs tooling/gates/lost-asserts.py")

    def test_the_settings_are_checked_on_a_schedule(self):
        # #211 N2: a setting that drifts from the documents fails where it is seen.
        on = {flow: on for flow, on, _ in workflows()}["setup-check.yml"]
        self.assertIn("schedule", on)
        self.assertIn("workflow_dispatch", on)


if __name__ == "__main__":
    unittest.main()
