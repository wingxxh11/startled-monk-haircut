#!/usr/bin/env python3

"""Entry point for the startled-monk-haircut make.fun bounty.

The entry text is kept verbatim below, as a single line, so this file holds
exactly the line the entry must contain.
"""

from pathlib import Path
import sys

ENTRY_TEXT = """
Your dots stopped with the barber's razor at my throat; I nodded 'shorter?' and left looking like a startled monk.
"""


def entry_from_source():
    """Return the single non-empty line held by ENTRY_TEXT."""
    lines = [line for line in ENTRY_TEXT.splitlines() if line.strip()]
    if len(lines) != 1:
        raise ValueError("ENTRY_TEXT must hold exactly one non-empty line")
    return lines[0]


def validate(entry):
    """Check the entry is a single line, 1-140 characters, and valid UTF-8."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    entry.encode("utf-8").decode("utf-8")


def write_entry(entry, script_path):
    """Write the entry with a trailing newline, preferring /output/entry.txt."""
    targets = [
        Path("/output/entry.txt"),
        script_path.parent / "output" / "entry.txt",
    ]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt in any writable location")


def verify_written(entry, target):
    """Check the file on disk equals the entry plus one trailing newline."""
    expected = (entry + "\n").encode("utf-8")
    actual = target.read_bytes()
    if actual != expected:
        raise ValueError(
            f"verification failed: {target} does not equal the entry plus one trailing newline"
        )


def main():
    script_path = Path(__file__).resolve()

    try:
        script_path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: {script_path} is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    try:
        entry = entry_from_source()
        validate(entry)
        target = write_entry(entry, script_path)
        verify_written(entry, target)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(len(entry))
    return 0


if __name__ == "__main__":
    sys.exit(main())