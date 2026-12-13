#!/usr/bin/env python3
"""Entry for the Make.fun bounty 'One Meeting That Should Have Been an Email'.

Reads the chosen line from prediction.txt, validates it is a single line of
at most 160 characters, and writes it to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 160


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "prediction.txt"), encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("error: prediction.txt not found beside main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError as exc:
        print(f"error: prediction.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # Normalise Windows line endings before validating: a stray \r must
    # never make a one-line entry look multi-line.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # One line: strip surrounding whitespace/newlines, reject inner newlines.
    line = text.strip()
    if not line:
        print("error: prediction.txt is empty", file=sys.stderr)
        return 1
    if "\n" in line:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} characters, max is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what the grader will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("error: /output/entry.txt does not match the validated line",
              file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
