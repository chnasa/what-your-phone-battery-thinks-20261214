"""What Your Phone Battery Really Thinks of You — make.fun entry.

Brief: one short line, 25 words or fewer, in the voice of a phone
battery down to its last 3%, summing up every choice that led to this
moment. Funniest wins; sharp everyday relatability second; punchy
economy third. The battery is a deadpan witness, and one specific
detail from an ordinary week does the work.

The line was chosen by a small pairwise tournament (12 variants,
two text judges) and then tightened once so the 3% is explicit and
the word budget is nearly full (23 of 25 words): the absurd-specific
count ("All 43 times") and the blame-flip in the final words need
the room. This module's only job is to write it out byte-for-byte,
deterministically, every run.
"""

import os

MAX_WORDS = 25
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

LINE = (
    "I'm at 3% because you spent my final hour checking if your ex "
    "watched your story. She didn't. I did. All 43 times."
)


def validate(line):
    """Fail fast if the line ever stops meeting the brief."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(
            "entry is %d words, brief allows at most %d" % (words, MAX_WORDS)
        )
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
