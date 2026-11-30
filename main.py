"""The Funniest Gym Excuse — make.fun entry program.

Writes one line (1-200 characters) to /output/entry.txt: the funniest
excuse for skipping the gym today. Nothing is built and nothing runs
beyond this text.
"""

import os

ENTRY = (
    "I made it to the gym car park at 6am, remembered leg day was "
    "yesterday, and drove straight home — the stairs can finish the job."
)


def main() -> None:
    # The sealed scorer gates on 1-200 UTF-8 chars, single line, not
    # only whitespace — assert the same bounds here so a bad edit
    # fails locally instead of at grading.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert "\r" not in text, "entry must be a single line"
    assert text == ENTRY, "entry literal has leading/trailing whitespace"
    assert all(ch.isprintable() for ch in text), "entry must be printable text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
