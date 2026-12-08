#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.

Standard library only, no network. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), or to stdout
with --print for a zero-side-effect inspection.
"""

import argparse
import os
import sys

ENTRY = (
    "Bloom the seasoning sachet in a spoonful of smoking-hot oil until it "
    "crackles and smells like a night market, then cook the noodles in that "
    "fragrant broth."
)

MIN_CHARS = 1
MAX_CHARS = 180


def gate_check(text: str) -> None:
    """Built-in gate check: UTF-8 text, 1-180 chars, non-blank, single line."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise SystemExit("gate failed: entry has leading/trailing whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: entry is {len(text)} chars, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-sentence noodle upgrade to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing a file",
    )
    args = parser.parse_args(argv)
    gate_check(ENTRY)
    if args.print:
        sys.stdout.write(ENTRY)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
