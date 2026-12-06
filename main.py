"""Machine-Written Warning Labels entry.

Writes one warning-label line to the grader output directory.
Stdlib only: the grader image has no third-party packages.
"""
import os
import sys

ENTRY = "WARNING: This phone has counted 214 'just five more minutes' and no longer believes a single one."


def main():
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1 to 200 characters, not only white space. Refuse to write
    # anything invalid rather than hand the grader a dead entry.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
