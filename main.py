#!/usr/bin/env python3
"""One petty line, written to the grader's output file.

The entry is a single line about the pettiest thing a program ever did.
No dependencies, no network, exit code 0.
"""

import os
import sys

ENTRY_TEXT = (
    "My spellchecker underlined my own name in red, suggested 'Nobody' "
    "instead, and refused to learn it."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def _looks_like_file(target):
    """True when the target names a file, not a directory."""
    return target.endswith(".txt") or os.path.isfile(target)


def resolve_output_path():
    """Pick the destination file from the environment.

    ENTRY_OUT wins: a .txt path (or an existing file) is used as-is,
    anything else is treated as a directory holding entry.txt.
    Without ENTRY_OUT, MAKEFUN_OUTPUT_DIR is used as a directory,
    and the last resort is /output/entry.txt.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if _looks_like_file(entry_out):
            return entry_out
        return os.path.join(entry_out, "entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return DEFAULT_OUTPUT


def check_entry_line(text):
    """Refuse anything that is not one short line.

    The bounty wants a single line of at most 140 characters, so the
    program fails loudly instead of shipping a broken entry.
    """
    if len(text) > 140:
        raise ValueError("entry is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    return text


def main():
    line = check_entry_line(ENTRY_TEXT)
    destination = resolve_output_path()
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
