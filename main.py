#!/usr/bin/env python3
"""The funniest thing your phone would say.

Writes one line, in the phone's own voice, to /output/entry.txt.
No network, no dependencies, fully deterministic.
"""

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Compose the phone's one-liner from its two beats.

    Beat one: the daily drop, told as the phone experiences it.
    Beat two: the twist — the phone is the one keeping receipts.
    """
    setup = "You drop me face-first every day, then cry when I crack."
    punch = "This is an abusive relationship, and I have the screenshots."
    return f"{setup} {punch}"


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    line = text.strip()
    if not line:
        raise SystemExit("entry must not be blank")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry length {len(line)} outside 1-200 gate")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    return line


def main() -> None:
    text = validate(build_line())
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
