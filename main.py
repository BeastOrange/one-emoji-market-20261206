"""Bounty entry: one emoji for the market today."""

from pathlib import Path

ENTRY = "🪤"

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(entry: str = ENTRY) -> None:
    """Write the entry line with a trailing newline to the first writable path."""
    payload = f"{entry}\n"
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    """Write and print the bounty entry."""
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
