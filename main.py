#!/usr/bin/env python3
"""One-sentence excuse from an umbrella that quit in the real storm.

The angle: a veteran of a hundred drizzles does the arithmetic on its
last sound spoke and picks early retirement over the owner's 9am
meeting -- shameless, specific, and almost reasonable.
"""

import os
import re
import sys

# Written for this entry: service record first, then the sideways gust,
# then the retirement decision as the punchline.
ENTRY = (
    "After a hundred drizzles shielding your coffee, laptop, and dignity, "
    "I saw that sideways gust, did the maths on my one good spoke, and "
    "chose early retirement over your 9am meeting."
)


def validate(text):
    """Return a list of problems; empty means the entry passes the gate."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if len(text) > 200:
        problems.append(f"entry is {len(text)} characters, over the 200 limit")
    # One sentence: exactly one terminal punctuation mark, at the end.
    terminals = re.findall(r"[.!?]", text)
    if len(terminals) != 1 or not text.rstrip().endswith((".", "!", "?")):
        problems.append(f"expected exactly one sentence, found {len(terminals)} terminators")
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
