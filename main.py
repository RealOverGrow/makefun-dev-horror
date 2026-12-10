#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — entry program.

Writes the winning line to /output/entry.txt after asserting the gate
verbatim from the kit: /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, and exactly ONE sentence.
"""
import os

LINE = "Dan pushed a hotfix from the airport Wi-Fi at gate B12, watched the deploy bar turn green, and then read the alert: every user's password reset link now pointed at his own inbox."

def is_one_sentence(text: str) -> bool:
    """One sentence = exactly one full stop, at the very end, nothing after it."""
    stripped = text.strip()
    return stripped.count(".") == 1 and stripped.endswith(".")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"gate failed: length {len(text)} not in 1..200"
    assert text.strip(), "gate failed: entry is only whitespace"
    assert is_one_sentence(text), "gate failed: entry is not exactly one sentence"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, 1 sentence, gate OK")


if __name__ == "__main__":
    main()
