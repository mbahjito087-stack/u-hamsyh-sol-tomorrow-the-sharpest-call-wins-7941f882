#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — one-call entry.

The call, priced off the live market at build time: SOL was $55.34,
down 19.6% in 24 hours, with a flush low of $53.50 after a high of
$68.87. After a washout that violent the sharp call is the relief
bounce, not the trend: dip buyers defend the flush low, shorts
cover into the bounce, and SOL closes tomorrow near $60. The
invalidation is checkable and tight — below $53 the bounce thesis
is dead, the low gave way and the call was wrong. The program
writes that single call to /output/entry.txt. The gate: the entry
must be UTF-8 text of 1 to 300 characters, not only white space,
with no trailing newline, so the file is byte for byte the call
itself.
"""

import argparse
import os
import sys

# The call: $60 tomorrow on the post-washout bounce, dead below $53.
CALL = "SOL closes tomorrow near $60: after today's 19% washout to $53.50, dip buyers defend the flush low and shorts cover into the bounce. Invalid below $53."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 300


def check_call(text):
    """The gate only accepts 1-300 characters of real text.

    It also rejects a call that is only white space, and one with
    leading or trailing whitespace or consecutive double spaces, so
    the call lands as one clean text a reader can check.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "call must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("call must not be only white space")
    if text != text.strip():
        raise ValueError("call must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("call must not contain consecutive double spaces")
    if len(text.split(". ")) != 2 or not text.endswith("."):
        raise ValueError("call must be exactly two sentences")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the call byte for byte, no trailing newline added."""
    check_call(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the call itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the call byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the SOL call to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the call (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(CALL, args.path)
    sys.stdout.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
