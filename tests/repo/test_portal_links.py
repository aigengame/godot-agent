"""Portal URL alignment across PyPI metadata, READMEs, and GitHub Releases."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import urlsplit

import pytest

from tests.repo.test_readme_i18n_sync import README, TRANSLATIONS
from tests.repo.workflow_support import workflow_job


ROOT = Path(__file__).resolve().parents[2]
PYPROJECT = ROOT / "pyproject.toml"
RELEASE_WORKFLOW = ROOT / ".github" / "workflows" / "release.yml"
PORTAL_LINK_RE = re.compile(r"\]\((https?://aigengame\.xyz[^)\s]*)\)")
EXPECTED_RELEASE_FOOTER = (
    "<!-- aigengame-godot-agent-portal-links -->\n\n"
    "---\n\n"
    "[Product overview & showcase](https://aigengame.xyz/godot-agent/) · "
    "[CLI, Agent Skill, or MCP?](https://aigengame.xyz/godot-mcp/)\n"
)
FAKE_GH_SCRIPT = """#!/usr/bin/env bash
set -euo pipefail
printf '%s\\n' "$*" >> "$FAKE_GH_STATE/calls.log"
cmd="$1"
sub="$2"
shift 2
if [[ "$cmd" != "release" ]]; then
  echo "unexpected gh command: $cmd" >&2
  exit 2
fi
case "$sub" in
  upload)
    exit 0
    ;;
  view)
    jq_expr=""
    while [[ $# -gt 0 ]]; do
      case "$1" in
        --jq)
          jq_expr="$2"
          shift 2
          ;;
        *)
          shift
          ;;
      esac
    done
    if [[ -f "$FAKE_GH_STATE/body_is_null" ]]; then
      if [[ "$jq_expr" == '.body // ""' ]]; then
        exit 0
      fi
      printf 'null\\n'
      exit 0
    fi
    cat "$FAKE_GH_STATE/body.txt"
    ;;
  edit)
    while [[ $# -gt 0 ]]; do
      case "$1" in
        --notes-file)
          cp "$2" "$FAKE_GH_STATE/body.txt"
          rm -f "$FAKE_GH_STATE/body_is_null"
          shift 2
          ;;
        --notes)
          printf '%s' "$2" > "$FAKE_GH_STATE/body.txt"
          rm -f "$FAKE_GH_STATE/body_is_null"
          shift 2
          ;;
        --notes=*)
          printf '%s' "${1#--notes=}" > "$FAKE_GH_STATE/body.txt"
          rm -f "$FAKE_GH_STATE/body_is_null"
          shift
          ;;
        *)
          shift
          ;;
      esac
    done
    ;;
  *)
    echo "unexpected gh release subcommand: $sub" >&2
    exit 2
    ;;
esac
"""


def _extract_step_run(job_yaml: str, step_name: str) -> str:
    step_header = f"      - name: {step_name}\n"
    _, found_step, after_header = job_yaml.partition(step_header)
    assert found_step, f"step not found: {step_name}"
    next_step = re.search(r"\n      - ", after_header)
    step_body = after_header[: next_step.start()] if next_step else after_header
    _, found_run, after_run = step_body.partition("        run: |\n")
    assert found_run, f"step has no literal run block: {step_name}"
    lines: list[str] = []
    for raw_line in after_run.splitlines():
        if not raw_line.strip():
            lines.append("")
            continue
        assert raw_line.startswith("          "), (
            f"unexpected indentation in {step_name}: {raw_line!r}"
        )
        lines.append(raw_line[10:])
    return "\n".join(lines) + "\n"


def _posix_bash() -> str | None:
    candidates: list[str] = []
    if sys.platform == "win32":
        git_path = shutil.which("git")
        if git_path:
            git_root = Path(git_path).resolve().parents[1]
            for rel in ("bin/bash.exe", "usr/bin/bash.exe"):
                candidate = git_root / rel
                if candidate.is_file():
                    candidates.append(str(candidate))
    which_bash = shutil.which("bash")
    if which_bash and "system32" not in which_bash.lower():
        candidates.append(which_bash)
    for candidate in candidates:
        try:
            probe = subprocess.run(
                [candidate, "-c", "printf ok"],
                capture_output=True,
                text=True,
                timeout=5,
            )
        except OSError:
            continue
        if probe.returncode == 0 and probe.stdout == "ok":
            return candidate
    return None


def test_pyproject_urls_route_to_dedicated_portal_pages_within_pypi_limits():
    data = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    urls: dict[str, str] = data["project"]["urls"]

    # Core Metadata serializes each entry as `Project-URL: <label>, <url>` and
    # PyPI Warehouse splits on the first comma; a comma in the label shifts the
    # tail of the label into the URL field and causes a 400 Bad Request upload error.
    for label, url in urls.items():
        assert len(label) <= 32, f"PyPI Project-URL label exceeds 32 chars: {label!r}"
        assert "," not in label, (
            f"PyPI Project-URL label must not contain commas: {label!r}"
        )
        parsed_label, _, parsed_url = f"{label}, {url}".partition(",")
        parsed = urlsplit(parsed_url.strip())
        assert parsed_label.strip() == label
        assert parsed.scheme == "https" and parsed.netloc, (
            f"Invalid serialized Project-URL target for {label!r}: {parsed_url!r}"
        )

    assert urls == {
        "Homepage": "https://aigengame.xyz/godot-agent/",
        "CLI vs Agent Skill vs MCP Guide": "https://aigengame.xyz/godot-mcp/",
        "AIGen Game Family": "https://aigengame.xyz/",
        "Repository": "https://github.com/aigengame/godot-agent",
        "Issues": "https://github.com/aigengame/godot-agent/issues",
        "Changelog": "https://github.com/aigengame/godot-agent/blob/main/CHANGELOG.md",
    }


def test_readmes_link_to_dedicated_product_and_mcp_subpages():
    readmes: dict[str, Path] = {"en": README, **TRANSLATIONS}

    for lang, path in readmes.items():
        prefix = (
            "https://aigengame.xyz/zh" if lang == "zh-CN" else "https://aigengame.xyz"
        )
        expected_links = [
            f"{prefix}/godot-agent/",
            f"{prefix}/godot-agent/",
            f"{prefix}/godot-mcp/",
            f"{prefix}/godot-mcp/",
            f"{prefix}/godot-agent/#showcase",
            f"{prefix}/godot-mcp/",
        ]
        actual_links = PORTAL_LINK_RE.findall(path.read_text(encoding="utf-8"))
        assert actual_links == expected_links, (
            f"{path.relative_to(ROOT)} portal links drifted: {actual_links}"
        )


def test_publish_github_release_appends_portal_links_idempotently(tmp_path):
    workflow = RELEASE_WORKFLOW.read_text(encoding="utf-8")
    publish_job = workflow_job(workflow, "publish-github-release")
    script = _extract_step_run(publish_job, "Publish GitHub Release")

    bash = _posix_bash()
    if bash is None:
        if sys.platform.startswith("linux"):
            pytest.fail("POSIX bash is required on Linux CI")
        pytest.skip("requires POSIX bash to execute the workflow shell step")

    fake_bin = tmp_path / "fake-bin"
    fake_bin.mkdir()
    gh_stub = fake_bin / "gh"
    gh_stub.write_text(FAKE_GH_SCRIPT, encoding="utf-8", newline="\n")
    gh_stub.chmod(0o755)

    dist_dir = tmp_path / "dist"
    dist_dir.mkdir()
    (dist_dir / "gda-0.25.1-py3-none-any.whl").write_bytes(b"wheel")

    state_dir = tmp_path / "gh-state"
    state_dir.mkdir()
    body_file = state_dir / "body.txt"
    calls_log = state_dir / "calls.log"
    null_marker = state_dir / "body_is_null"

    bash_dir = str(Path(bash).parent)
    base_path = os.environ.get("PATH", "")
    env = {
        **os.environ,
        "PATH": os.pathsep.join(["./fake-bin", bash_dir, base_path]),
        "FAKE_GH_STATE": "./gh-state",
        "RELEASE_TAG": "v0.25.1",
        "GITHUB_REPOSITORY": "aigengame/godot-agent",
    }

    def run_publish_step() -> list[str]:
        calls_log.unlink(missing_ok=True)
        subprocess.run(
            [bash, "--noprofile", "--norc", "-eo", "pipefail", "-c", script],
            cwd=tmp_path,
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        return calls_log.read_text(encoding="utf-8").splitlines()

    # 1. Existing changelog body: appends footer once and publishes via --notes-file.
    initial_notes = "## [0.25.1]\n\n### Bug Fixes\n\n* **gda:** fix links\n"
    body_file.write_text(initial_notes, encoding="utf-8", newline="\n")
    first_calls = run_publish_step()
    expected_stamped = initial_notes + "\n" + EXPECTED_RELEASE_FOOTER
    assert body_file.read_text(encoding="utf-8") == expected_stamped
    assert len(first_calls) == 3
    assert first_calls[0] == (
        "release upload v0.25.1 dist/gda-0.25.1-py3-none-any.whl "
        "--clobber --repo aigengame/godot-agent"
    )
    assert "--notes-file " in first_calls[2]
    assert "--draft=false --latest --repo aigengame/godot-agent" in first_calls[2]

    # 2. Rerun with marker already present: preserves body without rewriting notes.
    second_calls = run_publish_step()
    assert body_file.read_text(encoding="utf-8") == expected_stamped
    assert second_calls[2] == (
        "release edit v0.25.1 --draft=false --latest --repo aigengame/godot-agent"
    )

    # 3. Draft release with JSON null body: renders footer cleanly with no "null" or leading blank lines.
    body_file.unlink()
    null_marker.write_text("", encoding="utf-8")
    null_calls = run_publish_step()
    assert body_file.read_text(encoding="utf-8") == EXPECTED_RELEASE_FOOTER
    assert "--notes-file " in null_calls[2]
