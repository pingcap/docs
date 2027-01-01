"""Test actor guards on write-privileged workflows that consume secrets."""

import os
import re
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


def load_workflow(workflow_name):
    """Load a workflow without evaluating any GitHub expressions."""
    workflow_path = ROOT / ".github/workflows" / workflow_name
    return yaml.safe_load(workflow_path.read_text())


def load_job(workflow_name, job_name):
    """Load a job definition from a workflow."""
    return load_workflow(workflow_name)["jobs"][job_name]


class PrivilegedWorkflowActorTest(unittest.TestCase):
    def test_shared_authorization_allowlists_exactly_the_expected_accounts(self):
        step = load_job("authorize-privileged-workflow.yml", "authorize")["steps"][0]
        allowed_ids = re.findall(r"^\s+([0-9]+(?:\|[0-9]+)*)\) ;;$", step["run"], re.MULTILINE)
        self.assertEqual(len(allowed_ids), 1)
        self.assertCountEqual(allowed_ids[0].split("|"), ["30922556", "79440533", "47792576"])

    def test_gate_checks_current_permission_and_rerun_initiator(self):
        gate = load_job("authorize-privileged-workflow.yml", "authorize")["steps"][0]
        mock_api = """
gh() {
    case "$2" in
        */attempts/2)
            printf '{"triggering_actor":{"login":"rerunner","id":%s}}' "$RERUN_ID"
            ;;
        */collaborators/renamed/permission|*/collaborators/ti-chi-bot/permission)
            printf '{"user":{"id":%s},"permission":"%s"}' "$API_ID" "$ROLE"
            ;;
        */collaborators/rerunner/permission)
            printf '{"user":{"id":%s},"permission":"%s"}' "$RERUN_ID" "$RERUN_ROLE"
            ;;
        *) return 1 ;;
    esac
}
"""
        bot = {"ACTOR_ID": "108142056", "GITHUB_ACTOR": "ti-chi-bot[bot]"}
        push = {"GITHUB_EVENT_NAME": "push"}
        schedule = {"GITHUB_EVENT_NAME": "schedule"}
        links = {
            **schedule, "GITHUB_ACTOR": "ti-chi-bot", "ACTOR_ID": "71242396", "API_ID": "71242396",
            "GITHUB_WORKFLOW_REF": "pingcap/docs/.github/workflows/link.yaml@refs/heads/master",
        }
        cases = (
            ("links service account", links, True),
            ("read-only links account", {**links, "ROLE": "read"}, False),
            ("links account on another schedule", {**links, "GITHUB_WORKFLOW_REF": "other"}, False),
            ("translation dispatch", {
                **push, "GITHUB_REF": "refs/heads/i18n-zh-release-8.5",
                "GITHUB_WORKFLOW_REF": "pingcap/docs/.github/workflows/dispatch.yml@refs/heads/i18n-zh-release-8.5",
            }, True),
            ("authorized renamed commenter", {}, True),
            ("authorized manual dispatch", {"GITHUB_EVENT_NAME": "workflow_dispatch"}, True),
            ("authorized repository dispatch", {"GITHUB_EVENT_NAME": "repository_dispatch"}, True),
            ("unauthorized manual dispatch", {
                "GITHUB_EVENT_NAME": "workflow_dispatch", "ACTOR_ID": "42",
            }, False),
            ("unauthorized repository dispatch", {
                "GITHUB_EVENT_NAME": "repository_dispatch", "ACTOR_ID": "42",
            }, False),
            ("read-only repository dispatcher", {
                "GITHUB_EVENT_NAME": "repository_dispatch", "ROLE": "read",
            }, False),
            ("fork manual dispatch", {
                "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REPOSITORY": "fork/docs-cn",
            }, False),
            ("fork repository dispatch", {
                "GITHUB_EVENT_NAME": "repository_dispatch", "GITHUB_REPOSITORY": "fork/docs-cn",
            }, False),
            ("fork scheduled run", {
                "GITHUB_EVENT_NAME": "schedule", "GITHUB_REPOSITORY": "fork/docs-cn",
            }, False),
            ("public commenter", {"ACTOR_ID": "42", "COMMENT_AUTHOR_ID": "42"}, False),
            ("read-only allowlisted account", {
                "ACTOR_ID": "47792576", "COMMENT_AUTHOR_ID": "47792576",
                "API_ID": "47792576", "ROLE": "read",
            }, False),
            ("reassigned login", {"API_ID": "42"}, False),
            ("different comment author", {"COMMENT_AUTHOR_ID": "42"}, False),
            ("non-master dispatch", {
                "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF": "refs/heads/test",
            }, False),
            ("scheduled maintainer", schedule, True),
            ("scheduled merge app", {**schedule, **bot}, True),
            ("unknown scheduler", {**schedule, "ACTOR_ID": "42"}, False),
            ("former scheduler", {**schedule, "ROLE": "read"}, False),
            ("unprotected schedule", {**schedule, "GITHUB_REF_PROTECTED": "false"}, False),
            ("merge app push", {**push, **bot}, True),
            ("maintainer release push", {
                **push, "GITHUB_REF": "refs/heads/release-8.5",
                "GITHUB_WORKFLOW_REF": "pingcap/docs/.github/workflows/media.yml@refs/heads/release-8.5",
            }, True),
            ("unknown pusher", {**push, "ACTOR_ID": "42"}, False),
            ("unprotected push", {**push, **bot, "GITHUB_REF_PROTECTED": "false"}, False),
            ("fork push", {**push, **bot, "GITHUB_REPOSITORY": "fork/docs-cn"}, False),
            ("unrelated workflow", {**push, **bot, "GITHUB_WORKFLOW_REF": "other"}, False),
            ("tag push", {
                **push, **bot, "GITHUB_REF": "refs/tags/master",
                "GITHUB_WORKFLOW_REF": "pingcap/docs/.github/workflows/dispatch.yml@refs/tags/master",
            }, False),
            ("mismatched app login", {**push, "ACTOR_ID": "108142056"}, False),
            ("manual app dispatch", {**bot, "GITHUB_EVENT_NAME": "workflow_dispatch"}, False),
            ("unauthorized push rerun", {
                **push, **bot, "GITHUB_RUN_ATTEMPT": "2", "RERUN_ID": "108142056",
            }, False),
            ("authorized scheduled rerun", {**schedule, "GITHUB_RUN_ATTEMPT": "2"}, True),
            ("non-master scheduled run", {
                "GITHUB_EVENT_NAME": "schedule", "GITHUB_REF": "refs/heads/test",
            }, False),
            ("non-master repository dispatch", {
                "GITHUB_EVENT_NAME": "repository_dispatch", "GITHUB_REF": "refs/heads/test",
            }, False),
            ("tag dispatch", {
                "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF": "refs/tags/master",
            }, False),
            ("unexpected event", {"GITHUB_EVENT_NAME": "pull_request"}, False),
            ("authorized rerun", {"GITHUB_RUN_ATTEMPT": "2"}, True),
            ("unauthorized rerun", {"GITHUB_RUN_ATTEMPT": "2", "RERUN_ROLE": "read"}, False),
            ("original actor loses access", {"GITHUB_RUN_ATTEMPT": "2", "ROLE": "read"}, False),
            ("unauthorized scheduled rerun", {
                "GITHUB_EVENT_NAME": "schedule", "GITHUB_RUN_ATTEMPT": "2", "RERUN_ID": "42",
            }, False),
            ("unauthorized repository dispatch rerun", {
                "GITHUB_EVENT_NAME": "repository_dispatch", "GITHUB_RUN_ATTEMPT": "2",
                "RERUN_ID": "42",
            }, False),
        )
        with TemporaryDirectory() as directory:
            output = Path(directory) / "output"
            for name, overrides, allowed in cases:
                with self.subTest(case=name):
                    output.write_text("")
                    env = {
                        **os.environ,
                        "GITHUB_REPOSITORY": "pingcap/docs",
                        "GITHUB_REF": "refs/heads/master",
                        "GITHUB_EVENT_NAME": "issue_comment",
                        "GITHUB_ACTOR": "renamed",
                        "GITHUB_REF_PROTECTED": "true",
                        "GITHUB_WORKFLOW_REF": "pingcap/docs/.github/workflows/dispatch.yml@refs/heads/master",
                        "GITHUB_RUN_ID": "123",
                        "GITHUB_RUN_ATTEMPT": "1",
                        "GITHUB_OUTPUT": str(output),
                        "ACTOR_ID": "30922556",
                        "COMMENT_AUTHOR_ID": "30922556",
                        "API_ID": "30922556",
                        "ROLE": "admin",
                        "RERUN_ID": "79440533",
                        "RERUN_ROLE": "write",
                        **overrides,
                    }
                    result = subprocess.run(
                        ["bash", "-c", mock_api + gate["run"]],
                        env=env,
                        capture_output=True,
                        text=True,
                        timeout=5,
                    )
                    self.assertEqual(result.returncode == 0, allowed, result.stderr)
                    expected = f"attempt={env['GITHUB_RUN_ATTEMPT']}\n" if allowed else ""
                    self.assertEqual(output.read_text(), expected)

    def test_authorization_summary_documents_full_reruns(self):
        step = next(
            step for step in load_job("authorize-privileged-workflow.yml", "authorize")["steps"]
            if step.get("name") == "Show safe rerun instructions"
        )
        with TemporaryDirectory() as directory:
            summary = Path(directory) / "summary"
            subprocess.run(
                ["bash", "-e", "-c", step["run"]],
                env={**os.environ, "GITHUB_STEP_SUMMARY": str(summary)},
                check=True,
                timeout=5,
            )
            self.assertIn("**Re-run all jobs**", summary.read_text())

    def test_review_authorizes_only_manual_runs_or_review_comments(self):
        gate = load_job("doc_review.yml", "authorize")
        self.assertEqual(
            " ".join(gate["if"].split()),
            "github.event_name == 'workflow_dispatch' || ( "
            "github.event_name == 'issue_comment' && "
            "contains(github.event.comment.body, '/bot-review') )",
        )

    def test_translation_schedules_reach_the_shared_gate(self):
        for filename in ("translation-zh.yaml", "translation-cron.yml"):
            with self.subTest(workflow=filename):
                workflow = load_workflow(filename)
                events = workflow.get("on", workflow.get(True))
                self.assertTrue(events["schedule"])
                self.assertIn("workflow_dispatch", events)
                self.assertNotIn("if", workflow["jobs"]["authorize"])

    def test_privileged_jobs_require_the_shared_authorization_workflow(self):
        for filename, job_name in (
            ("dispatch.yml", "trigger"),
            ("media.yml", "upload"),
            ("doc_review.yml", "review"),
            ("translation-zh.yaml", "translate"),
            ("translation-cron.yml", "translate-ja"),
            ("sync-doc-pr-zh-to-en.yml", "sync-docs"),
            ("link.yaml", "linkChecker"),
            ("keywords.yaml", "check-keywords"),
        ):
            with self.subTest(workflow=filename):
                workflow = load_workflow(filename)
                gate = workflow["jobs"]["authorize"]
                self.assertEqual(
                    gate["uses"],
                    "./.github/workflows/authorize-privileged-workflow.yml",
                )
                self.assertEqual(gate["permissions"], {"actions": "read"})
                self.assertNotIn("secrets", gate)
                self.assertEqual(workflow["jobs"][job_name]["needs"], "authorize")
                self.assertEqual(
                    workflow["jobs"][job_name]["if"],
                    "needs.authorize.outputs.attempt == github.run_attempt",
                )

    def test_cdn_refresh_requires_current_authorization_and_upload(self):
        job = load_job("media.yml", "cdn-refresh")
        self.assertCountEqual(job["needs"], ["authorize", "upload"])
        self.assertEqual(job["if"], "needs.authorize.outputs.attempt == github.run_attempt")

    def test_keywords_uses_branch_data_without_switching_worktrees(self):
        workflow = load_workflow("keywords.yaml")
        self.assertEqual(workflow["permissions"], {})
        job = workflow["jobs"]["check-keywords"]
        self.assertEqual(job["permissions"], {"contents": "read", "issues": "write"})
        checkout = job["steps"][0]
        self.assertTrue(checkout["uses"].startswith("actions/checkout@"))
        self.assertIs(checkout["with"]["persist-credentials"], False)
        check = next(step["run"] for step in job["steps"] if step.get("id") == "check")
        self.assertIn('git show "refs/remotes/origin/${branch}:keywords.md"', check)
        self.assertIn('python3 -I ./scripts/check-keywords.py', check)
        self.assertIn('--keywords-file "$keywords_file"', check)
        self.assertNotRegex(check, r"\bgit\s+(?:checkout|switch|worktree)\b")
        self.assertNotIn("pip install", "\n".join(step.get("run", "") for step in job["steps"]))

    def test_keyword_checker_reads_the_explicit_data_file(self):
        with TemporaryDirectory() as directory:
            fixture = Path(directory)
            parser = fixture / "parser.y"
            parser.write_text('The following tokens belong to ReservedKeyword\n\tSELECT "SELECT"\n')
            branch_keywords = fixture / "release-keywords.md"
            branch_keywords.write_text("- SELECT (R)\n")
            (fixture / "keywords.md").write_text("- SELECT\n")
            command = [
                "python3", "-I", str(ROOT / "scripts/check-keywords.py"),
                "--download_from_url", "--parser_url", parser.as_uri(),
            ]
            for arguments, expected in (([], 1), (["--keywords-file", str(branch_keywords)], 0)):
                result = subprocess.run(
                    command + arguments, cwd=fixture, capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

    def test_ci_uses_read_only_repository_permissions(self):
        permissions = load_workflow("ci.yaml")["permissions"]
        self.assertEqual(permissions, {"contents": "read"})


if __name__ == "__main__":
    unittest.main()
