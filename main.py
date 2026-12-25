"""Resolution speedrun — write the one-line entry to ``entry.txt``.

The joke only works as a single breathless line, so this script treats
"one line, at most 160 characters" as a hard contract: :func:`_validate`
enforces it before anything touches disk, and :func:`main` reports a
violation on stderr with a non-zero exit code instead of writing a
submission that would be disqualified on a technicality.

On success the entry lands in ``/output/entry.txt`` (where the bounty
runner looks for it), or in ``./output/entry.txt`` when ``/output`` is not
writable, which keeps local runs and tests simple.
"""

import sys
from pathlib import Path

LINE = "My resolution was no snacks after dinner; by 9PM I was negotiating with the fridge like it owed me money."
MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
