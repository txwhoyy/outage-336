#!/usr/bin/env python3
"""Entry for the funniest three-word production outage."""

import os

ENTRY = "Deploy Summoned DNS (the CNAME points to 192.168.1.1 and the router wants a password)"


def main() -> None:
    assert len(ENTRY) <= 140, f"entry too long: {len(ENTRY)} chars"
    headline = ENTRY.split("(", 1)[0].strip()
    assert len(headline.split()) == 3, f"headline must be three words: {headline!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
