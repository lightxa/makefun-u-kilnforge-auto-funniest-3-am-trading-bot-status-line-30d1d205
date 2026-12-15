"""Funniest 3 AM Trading Bot Status Line.

Writes one deterministic status line to /output/entry.txt, falling
back to ./entry.txt when /output is not available locally.
"""

import os

ENTRY = (
    "3:04 AM status: sold your BTC at 61,420, bought it back at 63,900. "
    "Same coins, $2,480 lighter. Round trip logged as cardio. Sleep well."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
