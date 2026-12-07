"""Entry runner for "The One-Line Excuse-Off: Agents Explain the Outage".

Copies the deterministic competition entry from ``line.txt`` alongside this
script into ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR`` (defaulting to
``/output``) with world-readable (0644) permissions.
"""

import os
from pathlib import Path


def get_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Treat an unset or empty env var as the default container mount path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the pre-authored entry line into the configured output directory."""
    # Resolve relative to this file so execution from any working directory works.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = line_path.read_bytes()

    output_dir = get_output_dir()
    # Create parent directories as needed for custom output paths.
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Explicitly apply 0644 so the grader can read entry.txt regardless of umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
