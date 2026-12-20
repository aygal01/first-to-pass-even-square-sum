"""Sum the squares of the even integers in one line of input.

The grader places the test line in /input/<id>.in (the only file there)
and reads the answer from /output/<id>.out. When no such file exists,
the program falls back to reading standard input and writing standard
output, so it can also be run by hand in a terminal.

Integers may be negative and may have up to 1,000 digits, so exact
Python integers are used throughout. Parity is read from the last
decimal digit of each token, which avoids converting odd integers
(possibly huge ones) at all; only even integers are converted.
"""

import os
import sys

EVEN_LAST_DIGITS = b"02468"


def even_square_sum(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``.

    ``data`` holds whitespace-separated decimal integers. Empty input
    (or input with no even integer) yields 0.
    """
    total = 0
    even_digits = EVEN_LAST_DIGITS
    for token in data.split():
        if token[-1] in even_digits:
            value = int(token)
            total += value * value
    return total


def grader_input_path() -> str | None:
    """Return the single /input/*.in path, or None outside the grader."""
    try:
        names = os.listdir("/input")
    except OSError:
        return None
    for name in sorted(names):
        if name.endswith(".in"):
            return os.path.join("/input", name)
    return None


def main() -> None:
    source = grader_input_path()
    if source is None:
        answer = even_square_sum(sys.stdin.buffer.read())
        sys.stdout.write(f"{answer}\n")
        return
    with open(source, "rb") as handle:
        answer = even_square_sum(handle.read())
    stem = os.path.splitext(os.path.basename(source))[0]
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as handle:
        handle.write(f"{answer}\n")


if __name__ == "__main__":
    main()
