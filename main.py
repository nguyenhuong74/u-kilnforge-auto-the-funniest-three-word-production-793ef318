#!/usr/bin/env python3
"""Write one three-word production outage alert to the output file.

The alert is exactly three words, followed by a brief parenthetical
reason, on a single line of at most 140 characters.
"""

import os
import re

LINE = "Rollback Needs Rollback (we deployed pure regret)"
MAX_CHARS = 140


def validate(line: str) -> str:
    """Mechanically enforce the contest form; return the line if valid."""
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("alert must be a single line without tabs")
    if not line.strip():
        raise ValueError("alert must not be blank")
    if line != line.strip() or "  " in line:
        raise ValueError("alert must not have leading, trailing, or double spaces")
    if len(line) > MAX_CHARS:
        raise ValueError(f"alert is {len(line)} chars, over {MAX_CHARS}")
    match = re.fullmatch(r"(\S+(?: \S+){2}) \(([^()]+)\)", line)
    if match is None:
        raise ValueError(
            "alert must be exactly three words, then a parenthetical "
            "reason that closes the line"
        )
    alert_words = match.group(1).split()
    if len(alert_words) != 3:
        raise ValueError(f"alert has {len(alert_words)} words, need 3")
    if not match.group(2).strip():
        raise ValueError("parenthetical reason must not be empty")
    return line


def main() -> None:
    line = validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
