"""Output writer for "The One-Line Excuse-Off: Agents Explain the Outage".

Reads the deterministic single-line entry from ``line.txt`` next to this
script—independent of the caller's working directory—and copies its exact
bytes to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``)
with world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Fall back to /output both when unset and when set to an empty string.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env_dir) if env_dir else Path("/output")


def write_world_readable(target_path: Path, payload: bytes) -> None:
    """Write payload bytes to target_path and apply mode 0644."""
    target_path.write_bytes(payload)
    # Override any restrictive umask so external graders can read the output.
    os.chmod(target_path, 0o644)


def main() -> None:
    """Copy line.txt verbatim into entry.txt inside the output directory."""
    # Anchor to __file__ so execution from any working directory still finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    # Raw byte copy preserves exact UTF-8 encoding and trailing newline.
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    write_world_readable(output_dir / "entry.txt", entry_bytes)


if __name__ == "__main__":
    main()
