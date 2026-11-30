#!/usr/bin/env python3
"""The Solana One-Liner Open — deterministic one-line entry writer.

Writes the chosen one-liner to entry.txt in the harness output directory.
No network, no randomness: two runs produce byte-identical output.
"""
import os
import sys

LINE = "A street vendor in Jakarta gets paid on Solana before the customer walks away \u2014 400 milliseconds, less than a cent in fees, no bank in between."


def pick_output_dir():
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        sys.exit("line is %d characters, must be 1-200" % len(text))
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the line and nothing else.
    out_dir = pick_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
