#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to /output/entry.txt."""

import os

EXCUSE = (
    "I said 'almost done' in the status update before I'd started, "
    "then spent the week making that lie retroactively true, "
    "which somehow took longer than the work itself."
)


def main() -> None:
    # Gate checks: UTF-8 text, one non-blank line, 1-280 characters.
    assert EXCUSE.strip(), "excuse must not be blank"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert 1 <= len(EXCUSE) <= 280, f"excuse length {len(EXCUSE)} outside 1-280"
    EXCUSE.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
