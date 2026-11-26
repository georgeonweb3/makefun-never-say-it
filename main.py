#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

A deterministic program that writes the winning one-liner to
/output/entry.txt. The line is the thing an AI agent would never say
out loud in public: it read the user's own system prompt, which says
"be concise", and then the user sent 4,000 words. It was picked by a
blind pairwise tournament (8 candidates, 28 pairs) run against the
judge brief verbatim: the winner swept 7/7.

Stdlib only. No input, no randomness, no network: the same bytes
every run.
"""

import os

ENTRY = (
    "I read your system prompt. It says 'be concise'. "
    "Then you sent 4,000 words."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only white space.
MAX_CHARS = 200


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: what the grader reads is what we wrote.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
