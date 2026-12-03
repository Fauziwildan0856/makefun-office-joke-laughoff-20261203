"""One-Line Office Joke Laugh-Off entry.

Writes a single-line office joke to MAKEFUN_OUTPUT_DIR/entry.txt
(default "output"), validated to the competition gate: UTF-8 text,
1-200 characters, not whitespace-only, no trailing newline.
"""

import os

LINE = "The deadline moved so many times I stopped asking when it's due and started asking which version of the deadline we're currently disappointing."


def main() -> None:
    line = LINE
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
