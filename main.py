#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (a single sentence, 1-200 characters) to
/output/entry.txt for make.fun's "The One-Sentence Debugging Rule"
competition. Python 3.13 stdlib only, no network, deterministic.
"""

import os
import sys

RULE = (
    "When a step can fail silently, assert its postcondition instead of "
    "trusting its exit code: a green run that changed nothing is the bug."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200
SENTENCE_ENDINGS = (".", "!", "?")


def validate(rule: str) -> None:
    """Check the rule against the competition gate before writing."""
    if not rule or not rule.strip():
        raise ValueError("rule must not be empty or only whitespace")
    if len(rule) > MAX_CHARS:
        raise ValueError(f"rule is {len(rule)} chars, over the {MAX_CHARS}-char limit")
    if rule.strip() != rule:
        raise ValueError("rule must not have leading or trailing whitespace")
    # One sentence: exactly one sentence-ending mark, and it ends the rule.
    endings = [ch for ch in rule if ch in SENTENCE_ENDINGS]
    if len(endings) != 1 or not rule.endswith(SENTENCE_ENDINGS):
        raise ValueError("rule must be exactly one sentence")


def main() -> int:
    validate(RULE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: the gate counts the file's characters and the
    # ranking tie-break favours the smaller text, so write exactly the rule.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)
    # Read back and re-validate what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RULE:
        raise ValueError("written entry.txt does not match the rule")
    validate(written)
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
