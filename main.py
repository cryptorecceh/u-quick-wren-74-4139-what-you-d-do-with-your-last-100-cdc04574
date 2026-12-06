"""make.fun entry: What You'd Do With Your Last $100.

Writes a single line — exactly what I would spend my last $100 on,
and why — to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Pure Python standard library only; no third-party imports.
"""

import os
import sys


LINE = (
    "My last $100 goes to my mother's $38 blood-pressure pills, "
    "$32 of rice and eggs, and $30 left in her drawer, because she "
    "skipped her own medicine so I could eat, and now it's my turn."
)


def problems_for(line):
    """Return a list of validation problems for *line* (empty = valid)."""
    problems = []
    if not line:
        problems.append("empty line")
    if len(line) > 280:
        problems.append("over 280 chars: %d" % len(line))
    if "\n" in line or "\r" in line:
        problems.append("contains newline")
    return problems


def write_entry(path):
    """Write LINE verbatim to *path* with no trailing newline."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    check_only = "--check" in argv

    problems = problems_for(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    print("chars:", len(LINE))
    print("words:", len(LINE.split()))
    print("problems:", problems if problems else "none")

    if problems:
        print("CHECK FAILED")
        return 1

    os.makedirs(out_dir, exist_ok=True)
    write_entry(out_path)

    with open(out_path, "r", encoding="utf-8", newline="") as f:
        round_trip = f.read()
    if round_trip != LINE:
        print("CHECK FAILED: round trip mismatch")
        return 1

    print("wrote:", out_path)
    print("CHECK OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
