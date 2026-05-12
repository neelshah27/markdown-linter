import sys
from pathlib import Path

from mdlint.rules import check_heading_style, check_line_length, check_trailing_whitespace


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("usage: mdlint FILE [FILE...]", file=sys.stderr)
        return 2
    total = 0
    for path_str in args:
        lines = Path(path_str).read_text().splitlines()
        errors = (
            check_line_length(lines)
            + check_trailing_whitespace(lines)
            + check_heading_style(lines)
        )
        for e in errors:
            print(f"{path_str}:{e.line}: [{e.rule}] {e.message}")
            total += 1
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
