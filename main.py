"""Emit the competition entry line verbatim to the configured output directory.

Reads ``line.txt`` beside this module (independent of the caller's working
directory) and deterministically writes a world-readable ``entry.txt`` (0644)
to ``$MAKEFUN_OUTPUT_DIR`` or ``/output`` by default.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the competition line verbatim into the output directory."""
    # Anchor the input path to this script so execution works from any CWD.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the destination directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Transfer raw bytes verbatim to avoid newline translation and preserve
    # exact UTF-8 bytes, then mark entry.txt world-readable (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
