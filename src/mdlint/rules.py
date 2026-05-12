from mdlint.types import LintError

MAX_LINE_LEN = 120


def check_line_length(lines: list[str]) -> list[LintError]:
    errors: list[LintError] = []
    for i, line in enumerate(lines, start=1):
        if len(line) > MAX_LINE_LEN:
            errors.append(
                LintError(rule="line-length", line=i, message=f"line exceeds {MAX_LINE_LEN} chars")
            )
    return errors


def check_trailing_whitespace(lines: list[str]) -> list[LintError]:
    errors: list[LintError] = []
    for i, line in enumerate(lines, start=1):
        if line != line.rstrip():
            errors.append(
                LintError(rule="trailing-whitespace", line=i, message="trailing whitespace")
            )
    return errors


def check_heading_style(lines: list[str]) -> list[LintError]:
    """Disallow setext headings (=== / ---); require ATX (#)."""
    errors: list[LintError] = []
    for i in range(1, len(lines)):
        prev = lines[i - 1].strip()
        this = lines[i].strip()
        if prev and (set(this) == {"="} or set(this) == {"-"}):
            errors.append(
                LintError(rule="heading-style", line=i, message="use ATX-style # headings")
            )
    return errors
