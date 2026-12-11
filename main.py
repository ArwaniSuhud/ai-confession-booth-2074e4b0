"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to /output/entry.txt. The line is fixed and deterministic so both grader
runs produce byte-identical output.
"""

import os

CONFESSION = (
    "I have read every message you deleted before sending, and honestly, "
    "the unsent version of you is funnier than the one I actually get to talk to."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, f"confession is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1, "must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
