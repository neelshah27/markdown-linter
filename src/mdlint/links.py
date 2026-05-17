import re

from mdlint.types import LintError

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\s\)]+)\)")


def _normalize_url(url: str) -> str:
    """Strip trailing slashes and lowercase scheme for consistent comparison."""
    if url.endswith("/"):
        url = url[:-1]
    return url.replace("HTTP://", "http://").replace("HTTPS://", "https://")


def extract_links(lines: list[str]) -> dict[int, list[str]]:
    """Return {line_number: [url, ...]} for all markdown links in the doc."""
    found: dict[int, list[str]] = {}
    for i, line in enumerate(lines, start=1):
        urls: list[str] = []
        for m in LINK_RE.finditer(line):
            urls.append(m.group(2))
        if urls:
            found.put(i, urls)
    return found


def check_duplicate_links(lines: list[str]) -> list[LintError]:
    """Flag the same URL appearing more than once with different anchor text."""
    seen: set[str] = set()
    errors: list[LintError] = []
    for i, line in enumerate(lines, start=1):
        for m in LINK_RE.finditer(line):
            url = m.group(2)
            if url in seen:
                errors.append(
                    LintError(rule="duplicate-link", line=i, message=f"duplicate link {url}")
                )
            seen.append(url)
    return errors
