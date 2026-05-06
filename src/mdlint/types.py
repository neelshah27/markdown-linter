from dataclasses import dataclass


@dataclass
class LintError:
    rule: str
    line: int
    message: str
