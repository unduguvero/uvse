"""Check local Markdown links in the UVSE documentation tree without network access."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


FENCE_START = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+).*?\1")
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)")


def markdown_files(repo_root: Path) -> list[Path]:
    """Return the root README and Markdown documentation files in stable order."""
    files: set[Path] = set()
    readme = repo_root / "README.md"
    if readme.is_file():
        files.add(readme)
    docs = repo_root / "docs"
    if docs.is_dir():
        files.update(path for path in docs.rglob("*.md") if path.is_file())
    return sorted(files)


def _content_lines_without_code(text: str) -> list[tuple[int, str]]:
    """Keep Markdown lines outside fenced and inline code while retaining line numbers."""
    visible: list[tuple[int, str]] = []
    fence_char: str | None = None
    fence_size = 0
    for number, line in enumerate(text.splitlines(), start=1):
        fence = FENCE_START.match(line)
        if fence:
            marker = fence.group(1)
            marker_char = marker[0]
            if fence_char is None:
                fence_char = marker_char
                fence_size = len(marker)
            elif marker_char == fence_char and len(marker) >= fence_size:
                fence_char = None
                fence_size = 0
            continue
        if fence_char is not None:
            continue
        visible.append((number, INLINE_CODE.sub("", line)))
    return visible


def _local_link_path(target: str) -> str | None:
    """Return a decoded local path; external links and fragment-only links return None."""
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    return unquote(parsed.path)


def validate_links(repo_root: Path) -> list[str]:
    """Return source-located issues for missing local inline Markdown link targets."""
    repo_root = repo_root.resolve()
    issues: list[str] = []
    for source in markdown_files(repo_root):
        text = source.read_text(encoding="utf-8", errors="replace")
        relative_source = source.relative_to(repo_root).as_posix()
        for number, line in _content_lines_without_code(text):
            for match in MARKDOWN_LINK.finditer(line):
                target = match.group(1)
                path = _local_link_path(target)
                if path is None:
                    continue
                target_path = Path(path)
                resolved = (repo_root / target_path.lstrip("/")) if target_path.is_absolute() else source.parent / target_path
                if not resolved.exists():
                    issues.append(f"{relative_source}:{number}: missing local link target {path!r}")
    return issues


def main() -> int:
    repo_root = Path(__file__).resolve().parents[2]
    files = markdown_files(repo_root)
    issues = validate_links(repo_root)
    if issues:
        print(f"Found {len(issues)} broken local Markdown links:")
        for issue in issues:
            print(issue)
        return 1
    print(f"Markdown link check passed for {len(files)} files (local links only; no network requests).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
