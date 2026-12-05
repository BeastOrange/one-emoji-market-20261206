"""Bounty entry: one emoji for the market today."""

from pathlib import Path
from typing import Iterable, Optional

ENTRY = "🪤"

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_first_writable(paths: Iterable[Path], content: str) -> Optional[Path]:
    """Write content to the first writable path, returning that path or None."""
    # Prefer container-mounted /output, then shared /tmp, then workspace-local ./output.
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Write the entry line with a trailing newline and print it."""
    write_first_writable(OUTPUT_PATHS, f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
