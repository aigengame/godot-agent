"""Portal URL alignment across PyPI metadata, READMEs, and GitHub Releases."""

from pathlib import Path
import re
import tomllib


ROOT = Path(__file__).resolve().parents[2]
PYPROJECT = ROOT / "pyproject.toml"
RELEASE_WORKFLOW = ROOT / ".github" / "workflows" / "release.yml"
JOB_HEADER = re.compile(r"^  (?P<name>[A-Za-z0-9_-]+):\s*$", re.MULTILINE)


def _workflow_job(workflow: str, job_name: str) -> str:
    _, jobs_marker, jobs = workflow.partition("\njobs:\n")
    assert jobs_marker, "workflow has no jobs section"
    matches = list(JOB_HEADER.finditer(jobs))
    for index, match in enumerate(matches):
        if match.group("name") != job_name:
            continue
        end = matches[index + 1].start() if index + 1 < len(matches) else len(jobs)
        return jobs[match.start() : end]
    raise AssertionError(f"workflow job not found: {job_name}")


def test_pyproject_urls_route_to_dedicated_portal_pages_within_pypi_limits():
    data = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    urls: dict[str, str] = data["project"]["urls"]

    assert urls["Homepage"] == "https://aigengame.xyz/godot-agent/"
    assert urls["CLI vs Skill vs MCP Guide"] == "https://aigengame.xyz/godot-mcp/"
    assert urls["AIGen Game Family"] == "https://aigengame.xyz/"
    assert urls["Repository"] == "https://github.com/aigengame/godot-agent"
    assert urls["Issues"] == "https://github.com/aigengame/godot-agent/issues"
    assert (
        urls["Changelog"]
        == "https://github.com/aigengame/godot-agent/blob/main/CHANGELOG.md"
    )
    # PyPI Warehouse rejects Project-URL labels longer than 32 characters.
    oversized = {label: len(label) for label in urls if len(label) > 32}
    assert not oversized, f"PyPI Project-URL labels exceed 32 chars: {oversized}"


def test_readmes_link_to_dedicated_product_and_mcp_subpages():
    expectations = {
        ROOT / "README.md": (
            "https://aigengame.xyz/godot-agent/",
            "https://aigengame.xyz/godot-agent/#showcase",
            "https://aigengame.xyz/godot-mcp/",
        ),
        ROOT / "docs" / "README.zh-CN.md": (
            "https://aigengame.xyz/zh/godot-agent/",
            "https://aigengame.xyz/zh/godot-agent/#showcase",
            "https://aigengame.xyz/zh/godot-mcp/",
        ),
        ROOT / "docs" / "README.es.md": (
            "https://aigengame.xyz/godot-agent/",
            "https://aigengame.xyz/godot-agent/#showcase",
            "https://aigengame.xyz/godot-mcp/",
        ),
        ROOT / "docs" / "README.ja.md": (
            "https://aigengame.xyz/godot-agent/",
            "https://aigengame.xyz/godot-agent/#showcase",
            "https://aigengame.xyz/godot-mcp/",
        ),
    }
    stale_targets = (
        "](https://aigengame.xyz/)",
        "](https://aigengame.xyz/#showcase)",
        "](https://aigengame.xyz/zh/)",
        "](https://aigengame.xyz/zh/#showcase)",
    )

    for path, required_urls in expectations.items():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for url in required_urls:
            assert url in text, f"{rel} is missing required portal link: {url}"
        for stale in stale_targets:
            assert stale not in text, f"{rel} still links to root portal target {stale}"


def test_publish_github_release_appends_portal_links_idempotently():
    workflow = RELEASE_WORKFLOW.read_text(encoding="utf-8")
    publish_job = _workflow_job(workflow, "publish-github-release")

    assert 'marker="<!-- aigengame-godot-agent-portal-links -->"' in publish_job
    assert 'if [[ "$release_body" != *"$marker"* ]]; then' in publish_job
    assert "https://aigengame.xyz/godot-agent/" in publish_job
    assert "https://aigengame.xyz/godot-mcp/" in publish_job
    assert (
        'gh release edit "$RELEASE_TAG" --notes "$release_body" '
        '--draft=false --latest --repo "$GITHUB_REPOSITORY"'
    ) in publish_job
