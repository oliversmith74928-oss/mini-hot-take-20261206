"""Hot Take entry for make.fun u-pucuys-hot-take-adf310bb.

Writes one unhedged sentence (1-199 characters) stating a controversial
but true take on AI coding agents to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is absent).
Python standard library only. Deterministic: two runs produce
byte-identical output.
"""

import os

ENTRY = (
    "AI coding agents have already replaced the junior developer, "
    "and the only people still arguing otherwise are the ones billing "
    "by the hour for code review."
)


def main():
    # The gate requires 1-199 characters of non-whitespace text.
    line = ENTRY.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(line))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
