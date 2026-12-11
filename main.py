#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Cremini mushrooms, butter, thyme: leave untouched in a ripping-hot "
    "dry pan till crusty-golden, then foaming butter-baste with thyme "
    "— pure steakhouse umami."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local verification fallback when /output is not writable.
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
