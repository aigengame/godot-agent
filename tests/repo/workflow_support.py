"""Shared helpers for inspecting GitHub Actions workflow definitions in repo tests."""

import re


JOB_HEADER = re.compile(r"^  (?P<name>[A-Za-z0-9_-]+):\s*$", re.MULTILINE)


def workflow_job(workflow: str, job_name: str) -> str:
    """Return the raw YAML slice for a single top-level job in a workflow file."""
    _, jobs_marker, jobs = workflow.partition("\njobs:\n")
    assert jobs_marker, "workflow has no jobs section"
    matches = list(JOB_HEADER.finditer(jobs))
    for index, match in enumerate(matches):
        if match.group("name") != job_name:
            continue
        end = matches[index + 1].start() if index + 1 < len(matches) else len(jobs)
        return jobs[match.start() : end]
    raise AssertionError(f"workflow job not found: {job_name}")
